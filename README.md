# Backend Developer Assessment - Data Pipeline

A data pipeline with 3 Docker services: Flask API (mock data server), FastAPI (data ingestion pipeline), and PostgreSQL (data storage).

## Architecture

```
Flask (JSON) → FastAPI (Ingest) → PostgreSQL → API Response
```

## Prerequisites

- Docker Desktop (running)
- docker-compose

## Quick Start

```bash
# Start all services
docker-compose up -d --build

# Test Flask mock server
curl http://localhost:5000/api/health
curl http://localhost:5000/api/customers?page=1&limit=5
curl http://localhost:5000/api/customers/CUST001

# Ingest data from Flask into PostgreSQL
curl -X POST http://localhost:8000/api/ingest

# Query data from PostgreSQL via FastAPI
curl http://localhost:8000/api/customers?page=1&limit=5
curl http://localhost:8000/api/customers/CUST001
```

## Services

### Mock Server (Flask) - Port 5000
- `GET /api/health` - Health check
- `GET /api/customers?page=1&limit=10` - Paginated customer list
- `GET /api/customers/{id}` - Single customer by ID
- Serves 22 customers from JSON file with pagination support

### Pipeline Service (FastAPI) - Port 8000
- `GET /api/health` - Health check
- `POST /api/ingest` - Fetch all data from Flask (handles pagination) and upsert into PostgreSQL
- `GET /api/customers?page=1&limit=10` - Paginated customer list from database
- `GET /api/customers/{id}` - Single customer by ID from database

### PostgreSQL - Port 5432
- Database: customer_db
- Table: customers (with upsert support)

## Project Structure

```
backend-assessment/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── Dockerfile
    └── requirements.txt
```

## Tech Stack

- **Flask** - Mock REST API server
- **FastAPI** - Data ingestion pipeline and API
- **PostgreSQL 15** - Data storage
- **SQLAlchemy** - ORM with upsert support
- **Docker & Docker Compose** - Containerization
