from src.extract import extract_products
from src.transform import transform_products
from src.load import load_products

def run_pipeline():

    print("Starting ETL pipeline...")

    extract_products()

    transform_products()

    load_products()

    print("Pipeline completed successfully")

if __name__ == "__main__":
    run_pipeline()
