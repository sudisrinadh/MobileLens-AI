from collections import Counter


FEATURES = [
    "camera",
    "battery",
    "display",
    "performance",
    "charging",
    "thermal_performance",
    "build_quality",
    "value_for_money"
]


def calculate_analytics(results):

    total = len(results)

    if total == 0:
        raise ValueError("No analyzed reviews.")

    sentiment_counts = Counter(
        review["sentiment"]
        for review in results
    )

    sentiment_percentages = {
        sentiment: round(
            sentiment_counts.get(sentiment, 0)
            / total * 100, 2
        )
        for sentiment in [
            "Positive",
            "Negative",
            "Neutral",
            "Mixed"
        ]
    }

    feature_scores = {}

    for feature in FEATURES:

        mentioned = [
            review[feature]
            for review in results
            if review[feature] != "Not Mentioned"
        ]

        if mentioned:

            positive = mentioned.count("Positive")

            feature_scores[feature] = {
                "mentions": len(mentioned),
                "positive_percentage": round(
                    positive / len(mentioned) * 100, 2
                ),
                "negative_mentions": mentioned.count(
                    "Negative"
                )
            }

    complaints = Counter(
        complaint.strip().lower()
        for review in results
        for complaint in set(review["complaints"])
        if complaint.strip()
    )

    return {
        "total_reviews": total,
        "sentiment_percentages": sentiment_percentages,
        "feature_scores": feature_scores,
        "top_complaints": complaints.most_common(5)
    }