from urllib.parse import urlparse, parse_qs
import re


def validate_url(url):

    parsed = urlparse(url.strip())

    allowed_domains = [
        "flipkart.com",
        "www.flipkart.com"
    ]

    if parsed.scheme != "https":
        raise ValueError("Enter a valid HTTPS URL.")

    if parsed.hostname not in allowed_domains:
        raise ValueError("Only Flipkart URLs are supported.")

    if "/p/" not in parsed.path:
        raise ValueError("Enter a Flipkart product URL.")

    params = parse_qs(parsed.query)

    product_id = params.get("pid", [None])[0]

    if not product_id:
        raise ValueError("Product ID not found in URL.")

    if not re.fullmatch(r"[A-Za-z0-9]+", product_id):
        raise ValueError("Invalid product ID.")

    return product_id


if __name__ == "__main__":

    url = input("Enter Flipkart product URL: ")

    try:
        product_id = validate_url(url)
        print("Product ID:", product_id)

    except ValueError as error:
        print(error)