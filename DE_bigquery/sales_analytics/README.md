# Sales Analytics dbt Project

## Overview

This dbt project transforms raw sales data in BigQuery into actionable analytics.

## Project Structure

```
sales_analytics/
├── analyses/       # Ad-hoc SQL analyses
├── macros/         # Custom dbt macros
│   └── dynamic-partition.sql
├── models/         # dbt models
│   ├── example/    # Example models
│   ├── marts/      # Data marts
│   │   └── sales_final.sql
│   └── staging/    # Staging models
│       └── stg_sales.sql
├── seeds/          # Seed CSV files
├── snapshots/      # Snapshot models
├── tests/          # Data tests
├── target/         # Compiled SQL (generated)
├── .gitignore
├── .user.yml
├── dbt_project.yml
└── README.md
```

## Models

### Staging
- **stg_sales**: Cleans raw sales data from `analytics-427222.analytics.raw_sales`

### Marts
- **sales_final**: Aggregated sales by country, product, and month with total orders and revenue

## Macros
- **dynamic_partition**: Generates partition keys based on date granularity

## Commands

```bash
# Run models
dbt run

# Test models
dbt test

# Run specific model
dbt run --select sales_final

# Generate documentation
dbt docs generate
dbt docs serve
```

