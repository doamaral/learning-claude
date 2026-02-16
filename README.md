# Vibe Fake Data API

A REST API built with FastAPI that generates fake user data for testing purposes. Supports multiple locales with locale-specific names, addresses, job titles, and philosophical quotes.

## Project Structure

```
learning-claude/
├── src/
│   └── app/
│       ├── __init__.py
│       ├── main.py                  # FastAPI app and endpoint definitions
│       └── resources/
│           ├── __init__.py          # Re-exports all constants
│           └── constants.py         # Quotes, prefixes, and country names per locale
├── tests/
│   ├── __init__.py
│   ├── conftest.py                  # Shared pytest fixtures (TestClient)
│   ├── test_health.py               # Tests for GET /health
│   ├── test_uuid.py                 # Tests for GET /uuid
│   └── test_fake_user.py            # Tests for POST /fake-user
├── pyproject.toml                   # Project config, dependencies, and build settings
├── uv.lock                         # Dependency lock file
├── .python-version                  # Python version (3.12)
└── .gitignore
```

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) package manager

## Setup

1. Install uv (if not already installed):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Clone the repository and install dependencies:

```bash
git clone <repository-url>
cd learning-claude
uv sync
```

This creates a virtual environment in `.venv/` and installs all dependencies (including dev dependencies).

## Running the Server

Start the development server with auto-reload:

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

### Interactive Documentation

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

### `GET /health`

Returns the API health status.

```json
{"status": "ok"}
```

### `GET /uuid`

Generates a random UUID v4.

```json
{"uuid": "92ee806c-e9ca-4c48-a3c3-b1e4d947b8db"}
```

### `POST /fake-user`

Generates fake user data for testing.

**Request body (JSON):**

| Field    | Type   | Required | Default | Description                          |
|----------|--------|----------|---------|--------------------------------------|
| `sex`    | string | Yes      | -       | `male` or `female`                   |
| `locale` | string | No       | `pt_BR` | Locale code (e.g. `en_US`, `fr_FR`)  |

**Supported locales with full resources:** `pt_BR`, `pt_PT`, `en_US`, `es`, `fr_FR`, `de_DE`, `it_IT`, `ja_JP`, `ko_KR`, `zh_CN`

Any valid Faker locale is accepted — unsupported ones fall back to English defaults for quotes and prefixes.

**Example request:**

```bash
curl -X POST http://127.0.0.1:8000/fake-user \
  -H "Content-Type: application/json" \
  -d '{"sex": "female", "locale": "fr_FR"}'
```

**Example response:**

```json
{
  "id": "9858ec91-5858-47b7-9249-645b33026d8d",
  "sex": "female",
  "locale": "fr_FR",
  "prefix": "Mme.",
  "full_name": "Marie Dupont",
  "job": "Ingénieur",
  "address": {
    "street": "Rue de la Paix",
    "number": "42",
    "city": "Paris",
    "state": "Île-de-France",
    "zip_code": "75001",
    "country": "France"
  },
  "quote": {
    "text": "L'enfer, c'est les autres.",
    "author": "Jean-Paul Sartre"
  }
}
```

## Running Tests

Run the full test suite:

```bash
uv run pytest
```

Run with verbose output:

```bash
uv run pytest -v
```

### Coverage Reports

Generate a terminal coverage report:

```bash
uv run pytest --cov=app --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
uv run pytest --cov=app --cov-report=html
```

The HTML report will be generated in the `htmlcov/` directory. Open `htmlcov/index.html` in a browser to view it.

Generate both terminal and HTML reports at once:

```bash
uv run pytest --cov=app --cov-report=term-missing --cov-report=html
```

---

This whole project used only [Claude Code](https://claude.com/claude-code)
