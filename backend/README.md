# CoasterWait Backend

FastAPI proxy for the Queue-Times API with Redis caching.

## Prerequisites

- **Python 3.12** — managed via `.python-version`
- **uv** — [docs.astral.sh/uv](https://docs.astral.sh/uv/)
- **Redis** — `brew install redis`, start with `brew services start redis`

## Quick start

```bash
brew install redis && brew services start redis
uv sync
cp .env.example .env
make dev
curl http://localhost:8000/v1/health
```

## Commands

| Command | Action |
|---|---|
| `make dev` | Start hot-reload server |
| `make redis` | Check Redis is running |
| `make test` | Run test suite |
| `make lint` | Ruff check + format check |
| `make typecheck` | mypy strict |
| `make format` | Auto-format |

## Endpoints

```
GET /v1/health
GET /v1/parks
GET /v1/parks/{park_id}/rides
```
