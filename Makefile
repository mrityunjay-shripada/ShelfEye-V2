.PHONY: help up down logs seed migrate api web test lint

help:
	@echo "ShelfEye V2 – Development Commands"
	@echo ""
	@echo "  make up          Start infrastructure (Postgres, MinIO)"
	@echo "  make down        Stop infrastructure"
	@echo "  make logs        Tail infrastructure logs"
	@echo "  make seed        Create tables + seed demo data"
	@echo "  make migrate     Run Alembic migrations"
	@echo "  make api         Run API locally (requires venv)"
	@echo "  make web         Run frontend (requires npm install)"
	@echo "  make test        Run backend tests"
	@echo "  make lint        Lint Python code"

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f

seed:
	cd apps/api && python ../../scripts/seed_dev.py

migrate:
	cd apps/api && alembic upgrade head

api:
	cd apps/api && uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

web:
	cd apps/web && npm run dev

test:
	cd apps/api && pytest -q

lint:
	cd apps/api && ruff check src && mypy src --ignore-missing-imports
