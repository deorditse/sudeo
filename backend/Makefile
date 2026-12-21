.PHONY: sync test lint check run run-dev build

sync:
	uv sync --frozen --python 3.13

test:
	uv run --no-sync pytest

lint:
	uv run --no-sync ruff check .
	uv run --no-sync ruff format --check .

check: test lint

run:
	uv run --no-sync python -m app.run

run-dev:
	SUDEO_ENV=development uv run --no-sync python -m app.run

build:
	uv build
