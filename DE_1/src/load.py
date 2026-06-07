import pandas as pd
import psycopg2
import dotenv
import os
from logger import logger
from config import DB_CONFIG

dotenv.load_dotenv()

DB_CONFIG = DB_CONFIG

def load_products():

    df = pd.read_csv('data/processed/products.csv')
    
    conn = psycopg2.connect(**DB_CONFIG)
    
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id INT PRIMARY KEY,
            product_name VARCHAR(255),
            product_price DECIMAL(10, 2),
            product_description TEXT,
            product_category VARCHAR(255)
        )
    """)

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO products (product_id, product_name, product_price, product_description, product_category)
            VALUES (%s, %s, %s, %s, %s)
        """, (int(row['product_id']), row['product_name'], float(row['product_price']), row['product_description'], row['product_category']))

    conn.commit()
    cursor.close()
    conn.close()

    print(f"Loaded {len(df)} products into the database")
    logger.info(f"Loaded {len(df)} products into the database")

if __name__ == "__main__":
    load_products()