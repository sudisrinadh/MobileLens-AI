import requests
from config import REVIEW_API_URL, REVIEW_API_KEY

if not REVIEW_API_KEY:
    print("API key is missing.")
    exit()

headers = {
    "x-api-key": REVIEW_API_KEY
}

params = {
    "pid": "MOBHQV9YDG7CGRAM",
    "page": 1,
    "per_page": 10
}

try:
    response = requests.get(
        REVIEW_API_URL,
        headers=headers,
        params=params,
        timeout=60
    )

    print("Status Code:", response.status_code)
    print("API Response:")
    print(response.text)

except requests.RequestException as e:
    print("API request failed:", e)