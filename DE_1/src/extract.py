import requests
import json
from datetime import datetime
from logger import logger

def extract_products():

    url = "https://fakestoreapi.com/products"

    logger.info(f"Extracting products from {url}")

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
    except Exception as e:
        logger.error(f"Extraction Failed: {e}")
        raise


    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"data/raw/products_{timestamp}.json"

    if response.status_code == 200:
        products = response.json()
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(products, f)
        print(f"Saved {len(products)} products to {filename}")
        logger.info(f"Saved file {filename} with {len(products)} products")
        return filename
    else:
        print(f"Error: {response.status_code}")
        return None

if __name__ == "__main__":
    extract_products()
