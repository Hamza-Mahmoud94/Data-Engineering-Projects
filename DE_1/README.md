# E-commerce ETL Pipeline

## Overview

ETL pipeline that extracts product data from FakeStore API, transforms it using Pandas, and loads it into PostgreSQL. Can be run manually or orchestrated with Apache Airflow.

## Architecture

```
FakeStore API
    ↓
Extract (src/extract.py)
    ↓
Raw JSON (data/raw/)
    ↓
Transform (src/transform.py)
    ↓
Processed CSV (data/processed/)
    ↓
Load (src/load.py)
    ↓
PostgreSQL
```

Orchestrated with Airflow:
```
                 Airflow
                    ↓
      ┌──────── Extract ────────┐
      │                         │
      └──────→ Transform ───────┘
                    ↓
                 Load
                    ↓
              PostgreSQL
```

## Tech Stack

- Python 3.x
- Pandas (data transformation)
- PostgreSQL (data warehouse)
- Apache Airflow (orchestration)
- python-dotenv (environment variables)
- psycopg2 (PostgreSQL connection)

## Project Structure

```
DE_1/
├── dags/
│   └── ecommerce_etl.py  # Airflow DAG
├── data/
│   ├── raw/              # Raw JSON data
│   └── processed/        # Processed CSV data
├── logs/
│   └── etl.log           # Pipeline logs
├── src/
│   ├── __init__.py
│   ├── config.py         # Database configuration
│   ├── extract.py        # Extract logic
│   ├── load.py           # Load logic
│   ├── logger.py         # Logging setup
│   └── transform.py      # Transform logic
├── .env                  # Environment variables (create from template)
├── docker-compose.yaml   # PostgreSQL + Airflow (optional)
├── main.py               # Manual pipeline execution
└── requirements.txt      # Python dependencies
```

## Features

- API data ingestion from FakeStore API
- Data cleaning and transformation
- Data validation and type checking
- Incremental raw data storage
- PostgreSQL table creation and upsert loading
- Comprehensive logging
- Airflow DAG for orchestration

## Setup Instructions

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file with database credentials:
```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_db
DB_USER=your_user
DB_PASSWORD=your_password
```

3. (Optional) Start PostgreSQL with Docker:
```bash
docker-compose up -d
```

## How to Run

### Manual Execution
```bash
python main.py
```

### Airflow Orchestration
1. Place `dags/ecommerce_etl.py` in your Airflow DAGs folder
2. Start Airflow
3. Trigger the `ecommerce_etl` DAG

## Logs

Logs are saved to `logs/etl.log`
