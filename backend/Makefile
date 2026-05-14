.PHONY: dev test lint typecheck format redis

dev:
	uv run uvicorn app.main:app --reload

test:
	uv run pytest -v

lint:
	uv run ruff check .
	uv run ruff format --check .

typecheck:
	uv run mypy app

format:
	uv run ruff format .

redis:
	@echo "Redis should be running via: brew services start redis"
	@echo "Check status with: brew services list"
	@redis-cli ping || (echo "Redis is not running" && exit 1)
