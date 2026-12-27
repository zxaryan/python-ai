.PHONY: run test lint format

run:
	uv run uvicorn app.main:app --reload --app-dir src --port 8001

test:
	uv run pytest

lint:
	uv run ruff check .

format:
	uv run ruff format .