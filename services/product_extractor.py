
import requests
import json

from config import PRODUCT_API_URL, REVIEW_API_KEY


def fetch_product_data(product_id):

    if not REVIEW_API_KEY:
        raise ValueError("Review API key is missing")

    headers = {
        "x-api-key": REVIEW_API_KEY,
        "Accept": "application/json"
    }

    params = {
        "pid": product_id
    }

    response = requests.get(
        PRODUCT_API_URL,
        headers=headers,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    data = result.get("data", {})
    item = data.get("item", {})

    if not item:
        raise ValueError("Product details not found")

    rating = item.get("rating") or {}

    # Convert specifications into dictionary
    specifications = {}

    for group in item.get("specifications", []):

        group_name = group.get("group", "Other")

        specifications[group_name] = {
            spec["name"]: spec.get("value")
            for spec in group.get("items", [])
            if "name" in spec
        }

    # Normalize API response
    product = {
        "id": item.get("id", product_id),
        "name": item.get("title", "Unknown Product"),
        "brand": item.get("brand"),
        "price": item.get("price"),
        "original_price": item.get("original_price"),
        "currency": item.get("currency", "INR"),
        "rating": rating.get("score"),
        "rating_count": rating.get("count"),
        "review_count": rating.get("review_count"),
        "description": item.get("description"),
        "color": item.get("color"),
        "highlights": item.get("highlights", []),
        "images": item.get("images", []),
        "specifications": specifications,
        "url": item.get("url")
    }

    return product


# Test product extraction
if __name__ == "__main__":

    product = fetch_product_data(
        "MOBHQV9YDG7CGRAM"
    )

    print(json.dumps(
        product,
        indent=4,
        ensure_ascii=False
    ))
