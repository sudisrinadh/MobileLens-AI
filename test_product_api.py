import requests
from config import PRODUCT_API_URL, REVIEW_API_KEY

response = requests.get(
    PRODUCT_API_URL,
    headers={
        "x-api-key": REVIEW_API_KEY
    },
    params={
        "pid": "MOBHQV9YDG7CGRAM"
    },
    timeout=60
)

print("Status Code:", response.status_code)
print(response.text)