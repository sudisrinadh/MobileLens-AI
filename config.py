import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

APP_NAME = "MobileLens AI"

# Local LLM configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:3b"

# Review processing configuration
MAX_REVIEWS = 50
BATCH_SIZE = 1
REQUEST_TIMEOUT = 180

# Cache directory
CACHE_DIR = BASE_DIR / "data" / "cache"

# Scrappa API configuration
PRODUCT_API_URL = "https://scrappa.co/api/flipkart/product"

REVIEW_API_URL = "https://scrappa.co/api/flipkart/reviews"

REVIEW_API_KEY = os.getenv("REVIEW_API_KEY", "")