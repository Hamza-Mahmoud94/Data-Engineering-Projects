import json
import pandas as pd
import pathlib
from logger import logger

RAW_FOLDER = pathlib.Path("data/raw")
PROCESSED_FOLDER = pathlib.Path("data/processed")

def get_latest_raw_file():
    raw_files = list(RAW_FOLDER.glob("products_*.json"))

    if not raw_files:
        logger.error("No raw files found")
        raise FileNotFoundError("No raw files found")
    
    latest_file = max(raw_files, key=lambda x: x.stat().st_mtime)
    return latest_file

def transform_products():
    latest_file = get_latest_raw_file()
    with open(latest_file, "r", encoding="utf-8") as f:
        products = json.load(f)
    
    df = pd.DataFrame(products)
    df = df [["id", "title", "price", "description", "category"]]

    df.rename(
        columns={
            "id": "product_id",
            "title": "product_name",
            "price": "product_price",
            "description": "product_description",
            "category": "product_category"
        },
        inplace=True
    )

    df["product_name"] = df["product_name"].str.strip()
    df["product_price"] = pd.to_numeric(df["product_price"])
    df.drop_duplicates(subset=["product_id"], inplace=True)

    if df["product_id"].isnull().any():
        raise ValueError("Null product IDs found")

    if (df["product_price"] < 0).any():
        raise ValueError("Negative prices found")

    output_file = PROCESSED_FOLDER / "products.csv"
    df.to_csv(output_file, index=False)

    print(f"Saved {len(df)} products to {output_file}")
    logger.info(f"Saved {len(df)} products to {output_file}")

    return output_file


if __name__ == "__main__":
    transform_products()