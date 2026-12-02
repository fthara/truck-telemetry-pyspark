# Truck Telemetry Data Pipeline

An end-to-end fleet telemetry data engineering and backend platform built as a `uv` Python monorepo. It combines a multi-tenant **FastAPI** service (with SQLAlchemy and Alembic migrations), shared Pydantic contracts, and **PySpark** batch processing pipelines across Bronze, Silver, Gold, and Quarantine layers.

## Repository Structure

```text
truck-telemetry-pyspark/
├── apps/
│   ├── api/                 # FastAPI backend, SQLAlchemy models, and Alembic migrations
│   └── spark/               # PySpark data cleansing, deduplication, and aggregation jobs
├── packages/
│   └── shared/              # Shared Pydantic schemas and domain contracts
├── docker-compose.yaml      # Optional local PostgreSQL and container setup
├── pyproject.toml           # Root uv workspace configuration
└── uv.lock                  # Locked monorepo dependencies
```

## Architecture Overview

1. **Telemetry Generation & Ingestion:** Simulates stateful multi-tenant truck fleet events (GPS coordinates, speed, RPM, fuel level, odometer, and engine temperature) with controlled data anomalies for downstream validation.
2. **Backend & Fleet Management API (`apps/api`):** Multi-tenant REST API managing clients, drivers, vehicles, operational alerts, and curated fleet metrics. Supports both PostgreSQL (via Docker) and standalone local SQLite for offline development and testing.
3. **Distributed Cleansing & Lakehouse Pipeline (`apps/spark`):** Reads raw telemetry batches, enforces explicit schemas, deduplicates records via window functions, routes invalid/corrupted events to a Quarantine layer with rejection reasons, and produces curated Silver/Gold datasets.

## Tech Stack

- **Language & Tooling:** Python 3.12+, `uv` (monorepo workspaces)
- **Backend & Persistence:** FastAPI, Uvicorn, Pydantic v2, SQLAlchemy (Async), Alembic, PostgreSQL / SQLite (`aiosqlite`)
- **Data Processing:** Apache Spark (PySpark), PyArrow
- **Testing & Infra:** Pytest, Docker & Docker Compose *(optional)*

## Getting Started

### Prerequisites
- Python 3.12+
- [`uv`](https://docs.astral.sh/uv/) package manager
- OpenJDK 17 *(required for local PySpark execution)*
- Docker & Docker Compose *(optional — SQLite works out of the box without Docker)*

### Installation

Clone the repository and synchronize all workspace packages into the root virtual environment:

```bash
git clone https://github.com/fthara/truck-telemetry-pyspark.git
cd truck-telemetry-pyspark

uv sync --all-packages
```

### Running Locally (Offline / SQLite Mode)

Run database migrations and start the FastAPI server from the repository root without requiring Docker:

```bash
# 1. Apply Alembic migrations to a local SQLite database
cd apps/api
DATABASE_URL="sqlite+aiosqlite:///./local.db" uv run alembic upgrade head
cd ../..

# 2. Start the API server (interactive Swagger docs at http://127.0.0.1:8000/docs)
DATABASE_URL="sqlite+aiosqlite:///./apps/api/local.db" uv run uvicorn apps.api.app.main:app --reload
```

### Running with Docker (PostgreSQL Mode)

```bash
docker compose up --build
```

### Running Tests

```bash
uv run pytest
```