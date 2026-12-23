# Vyalaam Website

Official landing website and inquiry API for **Vyalaam**, built with **FastAPI**, **Uvicorn**, **Jinja2**, **Pydantic v2**, and **SQLite**.

## Project Structure

```text
vyalaam-website/
├── app/
│   ├── main.py          # FastAPI app factory, routes, middleware, and error handlers
│   ├── config.py        # Paths and environment-driven settings
│   ├── data.py          # Company positioning, core services, R&D roadmap, and leaders
│   ├── database.py      # SQLite persistence for project inquiries
│   ├── schemas.py       # Pydantic validation schemas
│   ├── static/
│   │   ├── css/styles.css
│   │   ├── js/main.js
│   │   └── images/      # Optimized Vyalaam emblem, favicon, and leader portraits
│   └── templates/
│       ├── base.html
│       ├── index.html
│       └── error.html
├── tests/
│   └── test_app.py      # Automated integration tests
├── run.py               # Uvicorn launcher
└── requirements.txt
```

## Setup & Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

Or run Uvicorn directly with auto-reload during development:

```powershell
.\.venv\Scripts\uvicorn.exe app.main:app --reload --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000` in your browser. Interactive API docs are available at `http://127.0.0.1:8000/api/docs`.

## Configuration (Optional Environment Variables)

| Variable | Default | Description |
| --- | --- | --- |
| `VYALAAM_HOST` | `127.0.0.1` | Server bind host for `run.py` |
| `VYALAAM_PORT` | `8000` | Server bind port for `run.py` |
| `VYALAAM_RELOAD` | `false` | Enable auto-reload in `run.py` |
| `VYALAAM_DB_PATH` | `data/vyalaam.db` | SQLite database file path |
| `VYALAAM_RATE_LIMIT_MAX` | `5` | Max inquiry submissions per IP per window |
| `VYALAAM_RATE_LIMIT_WINDOW` | `600` | Rate limit window in seconds |

## Run Tests

```powershell
.\.venv\Scripts\pytest.exe -v
```
