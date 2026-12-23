"""FastAPI application entrypoint and route definitions for Vyalaam."""

from __future__ import annotations

import logging
import time
from collections import defaultdict, deque
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config import (
    APP_NAME,
    DB_PATH,
    INQUIRY_RATE_LIMIT_MAX,
    INQUIRY_RATE_LIMIT_WINDOW_SECONDS,
    STATIC_DIR,
    TEMPLATES_DIR,
)
from app.data import (
    APPROACH_STEPS,
    COMPANY,
    INQUIRY_SERVICE_OPTIONS,
    LEADERS,
    RND_HORIZONS,
    SERVICE_CATEGORIES,
    SERVICE_LABELS_BY_SLUG,
    SERVICES,
)
from app.database import init_db, save_inquiry
from app.schemas import HealthResponse, InquiryCreate, InquiryResponse

logger = logging.getLogger("vyalaam")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

FIELD_LABELS: dict[str, str] = {
    "full_name": "Full name",
    "email": "Email address",
    "organization": "Organization",
    "service": "Service area",
    "message": "Project details",
}


class SlidingWindowRateLimiter:
    """Simple in-memory per-IP rate limiter for public form submissions."""

    def __init__(self, max_requests: int, window_seconds: int) -> None:
        self._max_requests = max_requests
        self._window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, key: str) -> bool:
        now = time.monotonic()
        cutoff = now - self._window_seconds
        bucket = self._hits[key]
        while bucket and bucket[0] < cutoff:
            bucket.popleft()
        if len(bucket) >= self._max_requests:
            return False
        bucket.append(now)
        return True


def _format_validation_errors(exc: RequestValidationError) -> dict[str, str]:
    """Convert Pydantic validation errors into clean field-keyed messages."""
    errors: dict[str, str] = {}
    for err in exc.errors():
        loc = err.get("loc", ())
        field = str(loc[-1]) if loc else "form"
        raw_msg = str(err.get("msg", "Invalid value."))
        msg = raw_msg.removeprefix("Value error, ").strip()
        if err.get("type") == "string_too_short":
            min_len = err.get("ctx", {}).get("min_length", "")
            label = FIELD_LABELS.get(field, field)
            msg = f"{label} must be at least {min_len} characters."
        elif err.get("type") == "string_too_long":
            max_len = err.get("ctx", {}).get("max_length", "")
            label = FIELD_LABELS.get(field, field)
            msg = f"{label} must be {max_len} characters or fewer."
        elif "email" in err.get("type", "") or err.get("type") == "value_error":
            if field == "email":
                msg = "Please enter a valid email address."
        errors.setdefault(field, msg)
    return errors


def create_app(db_path: Path | None = None) -> FastAPI:
    """Create and configure the Vyalaam FastAPI application instance."""
    resolved_db_path = db_path or DB_PATH
    limiter = SlidingWindowRateLimiter(
        max_requests=INQUIRY_RATE_LIMIT_MAX,
        window_seconds=INQUIRY_RATE_LIMIT_WINDOW_SECONDS,
    )

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        init_db(resolved_db_path)
        logger.info("Initialized inquiry database at %s", resolved_db_path)
        yield

    app = FastAPI(
        title=APP_NAME,
        description="Official landing website and inquiry API for Vyalaam.",
        version="1.0.0",
        lifespan=lifespan,
        docs_url="/api/docs",
        redoc_url=None,
    )

    app.state.db_path = resolved_db_path
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
    templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

    @app.middleware("http")
    async def add_security_headers(request: Request, call_next):
        response = await call_next(request)
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        return response

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        if request.url.path.startswith("/api/"):
            return JSONResponse(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                content={
                    "detail": "Please review the highlighted fields and try again.",
                    "field_errors": _format_validation_errors(exc),
                },
            )
        return templates.TemplateResponse(
            request=request,
            name="error.html",
            context={
                "company": COMPANY,
                "status_code": 422,
                "heading": "Invalid request",
                "detail": "The submitted request could not be processed.",
                "year": datetime.now(timezone.utc).year,
            },
            status_code=422,
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        if request.url.path.startswith("/api/"):
            return JSONResponse(
                status_code=exc.status_code,
                content={"detail": exc.detail},
            )
        is_not_found = exc.status_code == 404
        return templates.TemplateResponse(
            request=request,
            name="error.html",
            context={
                "company": COMPANY,
                "status_code": exc.status_code,
                "heading": "Page not found" if is_not_found else "Unable to load page",
                "detail": (
                    "The page you requested does not exist or may have moved."
                    if is_not_found
                    else "An unexpected error occurred while serving this request."
                ),
                "year": datetime.now(timezone.utc).year,
            },
            status_code=exc.status_code,
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        logger.exception("Unhandled error on %s", request.url.path, exc_info=exc)
        if request.url.path.startswith("/api/"):
            return JSONResponse(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                content={"detail": "An internal server error occurred. Please try again later."},
            )
        return templates.TemplateResponse(
            request=request,
            name="error.html",
            context={
                "company": COMPANY,
                "status_code": 500,
                "heading": "Server error",
                "detail": "Something went wrong on our end. Please try again shortly.",
                "year": datetime.now(timezone.utc).year,
            },
            status_code=500,
        )

    @app.get("/", response_class=HTMLResponse, include_in_schema=False)
    async def home(request: Request) -> HTMLResponse:
        context: dict[str, Any] = {
            "company": COMPANY,
            "service_categories": SERVICE_CATEGORIES,
            "services": SERVICES,
            "approach_steps": APPROACH_STEPS,
            "rnd_horizons": RND_HORIZONS,
            "leaders": LEADERS,
            "inquiry_options": INQUIRY_SERVICE_OPTIONS,
            "year": datetime.now(timezone.utc).year,
        }
        return templates.TemplateResponse(request=request, name="index.html", context=context)

    @app.get("/api/health", response_model=HealthResponse, tags=["system"])
    async def health() -> HealthResponse:
        return HealthResponse(status="ok", service=APP_NAME)

    @app.get("/api/services", tags=["content"])
    async def list_services() -> dict[str, Any]:
        return {"services": SERVICES}

    @app.get("/api/leaders", tags=["content"])
    async def list_leaders() -> dict[str, Any]:
        return {"leaders": LEADERS}

    @app.post(
        "/api/inquiries",
        response_model=InquiryResponse,
        status_code=status.HTTP_201_CREATED,
        tags=["inquiries"],
    )
    async def create_inquiry(payload: InquiryCreate, request: Request) -> InquiryResponse:
        # Silently accept bot submissions that populate the hidden honeypot field
        if payload.website:
            now_iso = datetime.now(timezone.utc).isoformat()
            return InquiryResponse(
                reference_id="VYL-RECEIVED",
                service_label=SERVICE_LABELS_BY_SLUG[payload.service],
                submitted_at=now_iso,
                message="Thank you. Your inquiry has been received.",
            )

        client_ip = request.client.host if request.client else "unknown"
        if not limiter.allow(client_ip):
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Too many inquiries submitted recently. Please wait a few minutes and try again.",
            )

        reference_id, submitted_at = save_inquiry(
            app.state.db_path,
            full_name=payload.full_name,
            email=str(payload.email),
            organization=payload.organization,
            service=payload.service,
            message=payload.message,
        )

        logger.info("Stored inquiry %s for service=%s", reference_id, payload.service)
        return InquiryResponse(
            reference_id=reference_id,
            service_label=SERVICE_LABELS_BY_SLUG[payload.service],
            submitted_at=submitted_at,
            message="Thank you for reaching out to Vyalaam. Your inquiry has been recorded.",
        )

    return app


app = create_app()
