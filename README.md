# Truck Telemetry Data Pipeline

An end-to-end data engineering project that simulates multi-tenant truck fleet telemetry via a **FastAPI** service and processes the raw events into analytics-ready datasets using **PySpark**.

## Architecture Overview

The pipeline follows a decoupled ingestion-to-analytics flow designed to handle concurrent data generation, schema validation, and batch transformations:

1. **Data Simulation & Ingestion (FastAPI):** Simulates real-time telemetry events (GPS coordinates, speed, fuel levels, engine diagnostics, and timestamps) across multiple fleet clients.
2. **Distributed Extraction & Transformation (PySpark):** Extracts raw telemetry payloads, enforces schema contracts, deduplicates records, handles missing/malformed sensor readings, and standardizes units and timestamps.
3. **Analytical Layer:** Outputs partitioned, clean datasets structured for downstream Business Intelligence queries and fleet performance monitoring.

## Tech Stack

- **Language:** Python 3.11+
- **API & Simulation:** FastAPI, Uvicorn, Pydantic
- **Data Processing:** Apache Spark (PySpark)
- **Containerization / Local Infra:** Docker & Docker Compose *(adjust if applicable)*

## Key Engineering Highlights

- **Multi-Tenant Simulation:** Generates isolated telemetry streams per client ID to mirror real-world B2B fleet ingestion scenarios.
- **Data Quality & Cleansing:** Implements null-handling rules, outlier filtering for sensor readings, and deterministic deduplication based on event keys and timestamps.
- **Scalable Processing:** Built with PySpark transformations to decouple ingestion throughput from analytical batch processing.

## Getting Started

### Prerequisites
- Python 3.11+
- Java 11 or 17 (required for PySpark)
- Docker & Docker Compose *(optional)*

### Installation

```bash
git clone [https://github.com/fthara/truck-telemetry-pyspark.git](https://github.com/fthara/truck-telemetry-pyspark.git)
cd truck-telemetry-pyspark

python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt