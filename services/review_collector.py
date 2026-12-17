import requests

from config import (
    REVIEW_API_URL,
    REVIEW_API_KEY,
    MAX_REVIEWS
)


def collect_reviews(product_id):

    headers = {
        "x-api-key": REVIEW_API_KEY,
        "Accept": "application/json"
    }

    reviews = []
    seen_ids = set()
    page = 1

    while len(reviews) < MAX_REVIEWS:

        params = {
            "pid": product_id,
            "page": page,
            "per_page": 10
        }

        response = requests.get(
            REVIEW_API_URL,
            headers=headers,
            params=params,
            timeout=60
        )

        response.raise_for_status()

        result = response.json()
        data = result["data"]
        items = data.get("items", data.get("reviews"))

        if not isinstance(items, list):
            raise ValueError(
                "Unexpected review API response format"
            )

        if not items:
            break

        for item in items:

            review_id = item.get("id")

            if review_id in seen_ids:
                continue

            seen_ids.add(review_id)

            reviews.append({
                "id": review_id,
                "rating": item.get("rating"),
                "text": item.get("text", ""),
                "title": item.get("title", ""),
                "url": item.get("url", "")
            })

        pagination = data.get("pagination", {})

        if not pagination.get("has_more", False):
            break

        page += 1

    if not reviews:
        raise ValueError("No customer reviews found")

    return reviews[:MAX_REVIEWS]