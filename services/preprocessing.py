def clean_reviews(reviews):

    cleaned_reviews = []
    seen_reviews = set()

    for review in reviews:

        text = review.get("text")

        if not isinstance(text, str):
            continue

        text = text.strip()

        if not text:
            continue

        review_key = (
            review.get("id") or text.lower()
        )

        if review_key in seen_reviews:
            continue

        seen_reviews.add(review_key)

        cleaned_reviews.append({
            "id": str(len(cleaned_reviews) + 1),
            "rating": review.get("rating"),
            "text": text
        })

    return cleaned_reviews