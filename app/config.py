"""Application configuration and filesystem paths."""

from __future__ import annotations

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
APP_DIR = BASE_DIR / "app"
STATIC_DIR = APP_DIR / "static"
TEMPLATES_DIR = APP_DIR / "templates"
DEFAULT_DB_PATH = BASE_DIR / "data" / "vyalaam.db"

APP_NAME = os.getenv("VYALAAM_APP_NAME", "Vyalaam")
APP_ENV = os.getenv("VYALAAM_ENV", "production")
DB_PATH = Path(os.getenv("VYALAAM_DB_PATH", str(DEFAULT_DB_PATH)))
CONTACT_EMAIL = os.getenv("VYALAAM_CONTACT_EMAIL", "contact@vyalaam.com")
INQUIRY_RATE_LIMIT_MAX = int(os.getenv("VYALAAM_RATE_LIMIT_MAX", "5"))
INQUIRY_RATE_LIMIT_WINDOW_SECONDS = int(os.getenv("VYALAAM_RATE_LIMIT_WINDOW", "600"))
