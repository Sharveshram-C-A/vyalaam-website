"""Lightweight SQLite persistence for website inquiries."""

from __future__ import annotations

import sqlite3
from collections.abc import Generator
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


def _ensure_parent_dir(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)


@contextmanager
def get_connection(db_path: Path) -> Generator[sqlite3.Connection, None, None]:
    """Open a configured SQLite connection with guaranteed cleanup."""
    _ensure_parent_dir(db_path)
    conn = sqlite3.connect(str(db_path), timeout=10.0)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA foreign_keys=ON;")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: Path) -> None:
    """Create the inquiries table if it does not already exist."""
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS inquiries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reference_id TEXT NOT NULL UNIQUE,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL,
                organization TEXT,
                service TEXT NOT NULL,
                message TEXT NOT NULL,
                submitted_at TEXT NOT NULL
            )
            """
        )


def save_inquiry(
    db_path: Path,
    *,
    full_name: str,
    email: str,
    organization: str | None,
    service: str,
    message: str,
) -> tuple[str, str]:
    """Persist a validated inquiry and return its reference ID and ISO timestamp."""
    now_utc = datetime.now(timezone.utc)
    reference_id = f"VYL-{now_utc.strftime('%Y%m%d')}-{uuid4().hex[:6].upper()}"
    submitted_at = now_utc.isoformat()

    with get_connection(db_path) as conn:
        conn.execute(
            """
            INSERT INTO inquiries (
                reference_id, full_name, email, organization, service, message, submitted_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (reference_id, full_name, email, organization, service, message, submitted_at),
        )

    return reference_id, submitted_at
