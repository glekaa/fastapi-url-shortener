# FastAPI URL Shortener

A RESTful API for shortening URLs, built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL**.

> This project is a solution to the [URL Shortening Service](https://roadmap.sh/projects/url-shortening-service) challenge from [roadmap.sh](https://roadmap.sh).

## Features

- Create short URLs with randomly generated codes
- Retrieve original URLs from short codes
- Update existing short URLs
- Delete short URLs
- Track and retrieve access statistics

## Tech Stack

| Technology | Purpose |
|------------|---------|
| FastAPI | Web framework |
| PostgreSQL | Database |
| SQLAlchemy 2.0 | Async ORM |
| Alembic | Database migrations |
| Docker | Containerization |

## Quick Start

Run everything with a single command:

```bash
docker compose up --build
```

This starts PostgreSQL, runs migrations, and launches the API at http://localhost:8000

```bash
docker compose down -v  # Stop and remove database volume
```

## Local Development

**Prerequisites:** Python 3.13+, PostgreSQL, [uv](https://docs.astral.sh/uv/)

```bash
# Install dependencies
uv sync

# Create database and run migrations
createdb url-shortener
uv run alembic upgrade head

# Start development server
uv run uvicorn app.main:app --reload
```

## Environment Variables

| Variable | Default |
|----------|---------|
| `DATABASE_URL` | `postgresql+asyncpg://postgres@localhost:5432/url-shortener` |

## API Reference

### Create Short URL

```http
POST /shorten
```

```json
{ "url": "https://www.example.com/some/long/url" }
```

**Response:** `201 Created`

```json
{
  "id": 1,
  "url": "https://www.example.com/some/long/url",
  "shortCode": "abc123",
  "createdAt": "2024-01-01T12:00:00Z",
  "updatedAt": "2024-01-01T12:00:00Z"
}
```

---

### Retrieve Original URL

```http
GET /shorten/{shortCode}
```

**Response:** `200 OK`

```json
{
  "id": 1,
  "url": "https://www.example.com/some/long/url",
  "shortCode": "abc123",
  "createdAt": "2024-01-01T12:00:00Z",
  "updatedAt": "2024-01-01T12:00:00Z"
}
```

---

### Update Short URL

```http
PUT /shorten/{shortCode}
```

```json
{ "url": "https://www.example.com/updated/url" }
```

**Response:** `200 OK`

```json
{
  "id": 1,
  "url": "https://www.example.com/updated/url",
  "shortCode": "abc123",
  "createdAt": "2024-01-01T12:00:00Z",
  "updatedAt": "2024-01-01T12:30:00Z"
}
```

---

### Delete Short URL

```http
DELETE /shorten/{shortCode}
```

**Response:** `204 No Content`

---

### Get URL Statistics

```http
GET /shorten/{shortCode}/stats
```

**Response:** `200 OK`

```json
{
  "id": 1,
  "url": "https://www.example.com/some/long/url",
  "shortCode": "abc123",
  "createdAt": "2024-01-01T12:00:00Z",
  "updatedAt": "2024-01-01T12:00:00Z",
  "accessCount": 42
}
```

## API Documentation

Interactive docs available when server is running:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Project Structure

```
├── app/
│   ├── main.py          # Routes and application
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   └── database.py      # Database config
├── migrations/          # Alembic migrations
├── docker-compose.yml
├── Dockerfile
└── pyproject.toml
```
