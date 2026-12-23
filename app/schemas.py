"""Pydantic schemas and strict validation for inquiry API endpoints."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

from app.data import ALLOWED_SERVICE_SLUGS


class InquiryCreate(BaseModel):
    """Incoming project inquiry payload submitted from the landing page."""

    model_config = ConfigDict(str_strip_whitespace=True)

    full_name: str = Field(min_length=2, max_length=100, description="Sender full name")
    email: EmailStr = Field(max_length=160, description="Sender email address")
    organization: str | None = Field(
        default=None,
        max_length=120,
        description="Optional company or institution name",
    )
    service: str = Field(description="Selected capability slug")
    message: str = Field(
        min_length=20,
        max_length=2000,
        description="Project scope, timeline, or question",
    )
    website: str = Field(
        default="",
        max_length=200,
        description="Hidden honeypot field; must remain empty for legitimate users",
    )

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value: str) -> str:
        if any(char.isdigit() for char in value) and not any(char.isalpha() for char in value):
            raise ValueError("Please enter a valid name using letters.")
        return value

    @field_validator("organization")
    @classmethod
    def normalize_organization(cls, value: str | None) -> str | None:
        if value is None or not value.strip():
            return None
        return value.strip()

    @field_validator("service")
    @classmethod
    def validate_service(cls, value: str) -> str:
        if value not in ALLOWED_SERVICE_SLUGS:
            raise ValueError("Please select a valid service category.")
        return value

    @field_validator("message")
    @classmethod
    def validate_message_substance(cls, value: str) -> str:
        if len(value.split()) < 4:
            raise ValueError("Please share at least a brief sentence describing your request.")
        return value


class InquiryResponse(BaseModel):
    """Structured confirmation returned after persisting an inquiry."""

    reference_id: str
    service_label: str
    submitted_at: str
    message: str


class HealthResponse(BaseModel):
    """Service health probe payload."""

    status: str
    service: str
