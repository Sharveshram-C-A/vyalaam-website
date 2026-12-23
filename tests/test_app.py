"""Automated tests for the Vyalaam FastAPI landing application."""

from __future__ import annotations

import sqlite3
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import create_app


def _make_client(tmp_path: Path) -> TestClient:
    db_file = tmp_path / "test_vyalaam.db"
    app = create_app(db_path=db_file)
    return TestClient(app)


def test_homepage_renders_brand_services_and_leaders(tmp_path: Path) -> None:
    with _make_client(tmp_path) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert response.headers["x-content-type-options"] == "nosniff"
    body = response.text
    for expected in [
        "VYALAAM",
        "Website Development",
        "Business Digital Solutions",
        "Application Development",
        "Automation &amp; AI Solutions",
        "Software Maintenance &amp; Enhancement",
        "Quantum Technology &amp; Advanced R&amp;D",
        "Jai Bharath A",
        "Sharvesh Ram C A",
        "Abishek Kumar K",
        "Vasikaran A",
    ]:
        assert expected in body


def test_health_and_content_endpoints(tmp_path: Path) -> None:
    with _make_client(tmp_path) as client:
        health = client.get("/api/health")
        assert health.status_code == 200
        assert health.json() == {"status": "ok", "service": "Vyalaam"}

        services = client.get("/api/services")
        assert services.status_code == 200
        assert len(services.json()["services"]) == 6

        leaders = client.get("/api/leaders")
        assert leaders.status_code == 200
        assert len(leaders.json()["leaders"]) == 4


def test_create_inquiry_persists_to_sqlite(tmp_path: Path) -> None:
    db_file = tmp_path / "test_vyalaam.db"
    app = create_app(db_path=db_file)
    with TestClient(app) as client:
        response = client.post(
            "/api/inquiries",
            json={
                "full_name": "Ananya Rao",
                "email": "ananya@example.com",
                "organization": "Example College",
                "service": "website-development",
                "message": "We need a redesigned institutional website with student portals.",
                "website": "",
            },
        )
    assert response.status_code == 201
    data = response.json()
    assert data["reference_id"].startswith("VYL-")
    assert "Website Development" in data["service_label"]

    with sqlite3.connect(str(db_file)) as conn:
        row = conn.execute(
            "SELECT full_name, email, organization, service FROM inquiries WHERE reference_id = ?",
            (data["reference_id"],),
        ).fetchone()
    assert row == ("Ananya Rao", "ananya@example.com", "Example College", "website-development")


def test_inquiry_validation_returns_field_errors(tmp_path: Path) -> None:
    with _make_client(tmp_path) as client:
        response = client.post(
            "/api/inquiries",
            json={
                "full_name": "A",
                "email": "not-an-email",
                "service": "unknown-service",
                "message": "short",
            },
        )
    assert response.status_code == 422
    field_errors = response.json()["field_errors"]
    assert "full_name" in field_errors
    assert "email" in field_errors
    assert "service" in field_errors
    assert "message" in field_errors


def test_honeypot_submission_not_stored(tmp_path: Path) -> None:
    db_file = tmp_path / "test_vyalaam.db"
    app = create_app(db_path=db_file)
    with TestClient(app) as client:
        response = client.post(
            "/api/inquiries",
            json={
                "full_name": "Bot Sender",
                "email": "bot@example.com",
                "service": "general-inquiry",
                "message": "This automated submission should be silently dropped.",
                "website": "https://spam.invalid",
            },
        )
    assert response.status_code == 201
    assert response.json()["reference_id"] == "VYL-RECEIVED"
    with sqlite3.connect(str(db_file)) as conn:
        count = conn.execute("SELECT COUNT(*) FROM inquiries").fetchone()[0]
    assert count == 0


def test_not_found_pages_and_api(tmp_path: Path) -> None:
    with _make_client(tmp_path) as client:
        html_404 = client.get("/does-not-exist")
        assert html_404.status_code == 404
        assert "Page not found" in html_404.text

        api_404 = client.get("/api/does-not-exist")
        assert api_404.status_code == 404
        assert "detail" in api_404.json()


def test_static_assets_are_served(tmp_path: Path) -> None:
    with _make_client(tmp_path) as client:
        for path in [
            "/static/css/styles.css",
            "/static/js/main.js",
            "/static/images/vyalaam-logo.webp",
            "/static/images/leader-ceo.webp",
            "/static/images/leader-cto.webp",
            "/static/images/leader-coo.webp",
            "/static/images/leader-cpo.webp",
        ]:
            resp = client.get(path)
            assert resp.status_code == 200, f"Failed to load {path}"
