from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from src.extract import extract_products
from src.transform import transform_products
from src.load import load_products

with DAG(
    dag_id="ecommerce_etl",
    start_date=datetime(2026, 6, 1),
    schedule="@daily",
    catchup=False
) as dag:

    extract_task = PythonOperator(
        task_id="extract",
        python_callable=extract_products
    )

    transform_task = PythonOperator(
        task_id="transform",
        python_callable=transform_products
    )

    load_task = PythonOperator(
        task_id="load",
        python_callable=load_products
    )

    extract_task >> transform_task >> load_task