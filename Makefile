.PHONY: install lint format test build check clean

install:
	uv sync

lint:
	uv run ruff check .

format:
	uv run ruff format .
	uv run ruff check --fix .

test:
	uv run pytest -v

build:
	uv build

check: lint test        ## what CI will run

clean:
	rm -rf dist .pytest_cache .ruff_cache