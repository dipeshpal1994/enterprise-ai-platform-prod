.PHONY: \
	install run serve \
	format lint type-check check \
	test verify \
	migrate downgrade revision history current \
	clean docs

# ============================================================================
# Development
# ============================================================================

install:
	python -m pip install --upgrade pip
	pip install -e ".[dev]"

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

serve: run

# ============================================================================
# Code Quality
# ============================================================================

format:
	ruff format .
	black .

lint:
	ruff check .

type-check:
	mypy app

check: lint type-check

# ============================================================================
# Testing
# ============================================================================

test:
	pytest -v

verify: check test current

# ============================================================================
# Database Migrations
# ============================================================================

migrate:
	alembic upgrade head

downgrade:
	alembic downgrade -1

revision:
	alembic revision --autogenerate -m "$(MSG)"

history:
	alembic history

current:
	alembic current

# ============================================================================
# Documentation
# ============================================================================

docs:
	@echo ""
	@echo "Swagger UI : http://localhost:8000/docs"
	@echo "ReDoc      : http://localhost:8000/redoc"
	@echo "OpenAPI    : http://localhost:8000/openapi.json"
	@echo ""

# ============================================================================
# Cleanup
# ============================================================================

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf \
		.pytest_cache \
		.mypy_cache \
		.ruff_cache \
		.coverage \
		htmlcov \
		build \
		dist \
		*.egg-info
