# BigQuery Sales Analytics with dbt

## Overview

dbt project for sales analytics on Google BigQuery. Transforms raw sales data into aggregated insights.

## Architecture

```
Raw Sales Data (BigQuery Table)
    ↓
dbt Staging Model (stg_sales)
    ↓
dbt Mart Model (sales_final)
    ↓
Aggregated Sales Analytics (BigQuery Table/View)
```

## Tech Stack

- dbt (data build tool)
- Google BigQuery (data warehouse)
- Python (dbt environment)

## Project Structure

```
DE_bigquery/
├── sales_analytics/         # dbt project directory
│   ├── analyses/            # Ad-hoc analyses
│   ├── macros/              # Custom dbt macros
│   │   └── dynamic-partition.sql
│   ├── models/              # dbt models
│   │   ├── example/         # Example models
│   │   ├── marts/           # Final data marts
│   │   │   └── sales_final.sql
│   │   └── staging/         # Staging models
│   │       └── stg_sales.sql
│   ├── seeds/               # Seed data
│   ├── snapshots/           # Snapshots
│   ├── tests/               # Data tests
│   ├── .gitignore
│   ├── .user.yml
│   ├── README.md
│   └── dbt_project.yml      # dbt project config
├── dbt-env/                 # Python virtual environment (ignored)
├── .user.yml
└── dbt_project.yml          # Root dbt project config
```

## Features

- Staging model for raw sales data
- Final mart model with aggregated sales by country, product, and month
- Custom macro for dynamic partitioning
- BigQuery integration

## Setup Instructions

1. Create and activate virtual environment:
```bash
python -m venv dbt-env
# Windows
.\dbt-env\Scripts\activate
# Linux/Mac
source dbt-env/bin/activate
```

2. Install dbt-bigquery:
```bash
pip install dbt-bigquery
```

3. Configure dbt profile (~/.dbt/profiles.yml):
```yaml
sales_analytics:
  target: dev
  outputs:
    dev:
      type: bigquery
      method: service-account
      project: analytics-427222
      dataset: analytics
      keyfile: /path/to/your/service-account.json
      threads: 1
      timeout_seconds: 300
      location: US
```

## How to Run

Navigate to `sales_analytics/` directory and run:

```bash
# Run all models
dbt run

# Test models
dbt test

# Seed data
dbt seed

# Generate docs
dbt docs generate
dbt docs serve
```

## dbt Models

- **stg_sales**: Staging model that cleans and prepares raw sales data
- **sales_final**: Final mart model with aggregated sales metrics
