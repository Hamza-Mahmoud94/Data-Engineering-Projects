# E-commerce ETL Pipeline

## Overview

ETL pipeline that extracts product data from FakeStore API, transforms it using Pandas, and loads it into PostgreSQL.

## Architecture

FakeStore API
↓
Extract
↓
Raw JSON
↓
Transform
↓
PostgreSQL

## Tech Stack

- Python
- Pandas
- PostgreSQL
- Git

## Features

- API ingestion
- Data validation
- Incremental raw storage
- Upsert loading
- Logging
- Error handling

## EXPLAINATORY STEPS
1. Extracting the data from the fakestoreapi.com *API*
2. Saving the raw json in data/raw folder
3. Transforming the data (cleaning, modifying types, removing duplicates)
4. Saving the transformed data into a .csv file in the data/processed folder
5. Creating the postgreSQL Table 
6. Loading the data to the created table
7. Logs are saved in the file logs/etl.log  

                 Airflow
                    ↓
      ┌──────── Extract ────────┐
      │                         │
      └──────→ Transform ───────┘
                    ↓
                 Load
                    ↓
              PostgreSQL

## How to Run

python main.py
