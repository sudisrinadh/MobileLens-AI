import json

from typing import Literal
from pydantic import BaseModel

from config import BASE_DIR, BATCH_SIZE

from services.ollama_client import generate_response


Sentiment = Literal[
    "Positive",
    "Negative",
    "Neutral",
    "Mixed"
]

AspectSentiment = Literal[
    "Positive",
    "Negative",
    "Neutral",
    "Mixed",
    "Not Mentioned"
]


class ReviewAnalysis(BaseModel):

    id: str
    sentiment: Sentiment

    camera: AspectSentiment
    battery: AspectSentiment
    display: AspectSentiment
    performance: AspectSentiment
    charging: AspectSentiment
    thermal_performance: AspectSentiment
    build_quality: AspectSentiment
    value_for_money: AspectSentiment

    complaints: list[str]
    summary: str


class BatchAnalysis(BaseModel):

    reviews: list[ReviewAnalysis]


def analyze_reviews(reviews, progress_callback=None):

    prompt_template = (
        BASE_DIR / "prompts" / "sentiment_prompt.txt"
    ).read_text(encoding="utf-8")

    results = []

    for start in range(0, len(reviews), BATCH_SIZE):

        batch = reviews[start:start + BATCH_SIZE]

        prompt = (
            prompt_template
            + "\nCustomer reviews:\n"
            + json.dumps(batch, ensure_ascii=False)
        )

        response = generate_response(
            prompt,
            schema=BatchAnalysis.model_json_schema()
        )

        validated = BatchAnalysis.model_validate_json(
            response
        )

        expected_ids = {
            review["id"] for review in batch
        }

        actual_ids = {
            review.id for review in validated.reviews
        }

        if (
            expected_ids != actual_ids
            or len(validated.reviews) != len(batch)
        ):
            raise ValueError(
                "LLM returned incomplete or duplicate results."
            )

        results.extend(
            review.model_dump()
            for review in validated.reviews
        )

        if progress_callback:
            progress_callback(
                len(results) / len(reviews)
            )

    return results


if __name__ == "__main__":

    sample = [{
        "id": "1",
        "rating": 3,
        "text": (
            "Excellent camera but poor battery "
            "and heating issues."
        )
    }]

    results = analyze_reviews(sample)

    print(json.dumps(results, indent=4))