from services.preprocessing import clean_reviews
from services.sentiment_analyzer import analyze_reviews
from services.analytics import calculate_analytics
from services.recommender import generate_recommendation


product = {
    "name": "Test Smartphone",
    "price": 24999
}

reviews = [
    {
        "id": "1",
        "text": "Excellent camera and display."
    },
    {
        "id": "2",
        "text": "Battery drains very quickly."
    },
    {
        "id": "3",
        "text": "Smooth performance but heating issues."
    },
    {
        "id": "4",
        "text": "Good battery and fast charging."
    }
]

cleaned = clean_reviews(reviews)

results = analyze_reviews(cleaned)

analytics = calculate_analytics(results)

report = generate_recommendation(
    product,
    analytics
)

print("\nANALYTICS:\n")
print(analytics)

print("\nAI REPORT:\n")
print(report)