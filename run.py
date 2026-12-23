"""Run the Vyalaam FastAPI application with Uvicorn."""

from __future__ import annotations

import os

import uvicorn


def main() -> None:
    host = os.getenv("VYALAAM_HOST", "127.0.0.1")
    port = int(os.getenv("VYALAAM_PORT", "8000"))
    reload_enabled = os.getenv("VYALAAM_RELOAD", "false").lower() in {"1", "true", "yes"}
    uvicorn.run("app.main:app", host=host, port=port, reload=reload_enabled)


if __name__ == "__main__":
    main()
