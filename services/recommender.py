import json

from config import BASE_DIR

from services.ollama_client import generate_response


def generate_recommendation(product, analytics):

    prompt_template = (
        BASE_DIR / "prompts"
        / "recommendation_prompt.txt"
    ).read_text(encoding="utf-8")

    data = {
        "product": product,
        "review_analysis": analytics
    }

    prompt = (
        prompt_template
        + "\nAnalysis data:\n"
        + json.dumps(data, ensure_ascii=False)
    )

    return generate_response(prompt)