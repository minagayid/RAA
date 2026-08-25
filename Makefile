.PHONY: backend-install frontend-install test lint build dev-backend dev-frontend docker

backend-install:
	python -m pip install -e "backend[dev]"

frontend-install:
	cd frontend && npm ci

test:
	cd backend && python -m pytest -q

lint:
	cd backend && python -m ruff check app tests

build:
	cd frontend && npm run build

dev-backend:
	python -m uvicorn app.main:application --app-dir backend --host 127.0.0.1 --port 8000 --reload

dev-frontend:
	cd frontend && npm run dev

docker:
	docker compose up --build
