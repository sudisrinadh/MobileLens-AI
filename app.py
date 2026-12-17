import streamlit as st
import pandas as pd
import plotly.express as px

from config import MODEL_NAME

from services.url_validator import validate_url
from services.product_extractor import fetch_product_data
from services.review_collector import collect_reviews
from services.preprocessing import clean_reviews
from services.sentiment_analyzer import analyze_reviews
from services.analytics import calculate_analytics
from services.recommender import generate_recommendation


st.set_page_config(
    page_title="MobileLens AI",
    page_icon="📱",
    layout="wide"
)

st.title("📱 MobileLens AI")

st.subheader(
    "Generative AI Smartphone Review Analyzer"
)

st.caption("Developed by Srinadh Sudi")

st.markdown(
    "Paste a Flipkart mobile phone URL to analyze "
    "customer reviews and generate buying advice."
)

url = st.text_input(
    "Enter Flipkart product URL",
    placeholder="https://www.flipkart.com/..."
)

st.sidebar.title("Application Details")

st.sidebar.write("Model:", MODEL_NAME)

st.sidebar.write("LLM Provider: Ollama")

st.sidebar.write("Execution: Local")

st.sidebar.write("Analysis: Generative AI")


if st.button(
    "Analyze Product",
    type="primary",
    use_container_width=True
):

    st.session_state.pop("report", None)

    if not url.strip():

        st.warning("Please enter a product URL.")

    else:

        try:

            product_id = validate_url(url)

            with st.spinner(
                "Retrieving product information and reviews..."
            ):
                product = fetch_product_data(product_id)
                reviews = collect_reviews(product_id)

                reviews = clean_reviews(reviews)

            if not reviews:
                raise ValueError(
                    "No valid reviews available."
                )

            st.info(
                f"{len(reviews)} reviews collected."
            )

            progress = st.progress(
                0.0,
                text="Analyzing reviews using Ollama..."
            )

            def update_progress(value):

                progress.progress(
                    value,
                    text="Analyzing customer reviews..."
                )

            results = analyze_reviews(
                reviews,
                progress_callback=update_progress
            )

            progress.empty()

            analytics = calculate_analytics(results)

            with st.spinner(
                "Generating AI buying recommendation..."
            ):

                recommendation = generate_recommendation(
                    product,
                    analytics
                )

            st.session_state["report"] = {
                "product": product,
                "analytics": analytics,
                "recommendation": recommendation,
                "results": results
            }

        except Exception as error:

            st.error(f"Analysis failed: {error}")


if "report" in st.session_state:

    report = st.session_state["report"]

    product = report["product"]
    analytics = report["analytics"]

    st.divider()

    st.header(
        product.get("name", "Product")
    )

    col1, col2, col3 = st.columns(3)

    price = product.get("price")

    col1.metric(
        "Price",
        f"₹{price}" if price is not None else "Unavailable"
    )

    col2.metric(
        "Product Rating",
        product.get("rating", "Unavailable")
    )

    col3.metric(
        "Reviews Analyzed",
        analytics["total_reviews"]
    )

    with st.expander("Product Specifications"):

        st.json(
            product.get("specifications", {})
        )

    overview, features, ai_report, raw = st.tabs([
        "Overview",
        "Feature Analysis",
        "AI Recommendation",
        "Review Details"
    ])

    with overview:

        st.subheader("Customer Sentiment")

        sentiments = analytics[
            "sentiment_percentages"
        ]

        columns = st.columns(4)

        for column, (name, value) in zip(
            columns, sentiments.items()
        ):

            column.metric(name, f"{value}%")

        sentiment_df = pd.DataFrame({
            "Sentiment": list(sentiments.keys()),
            "Percentage": list(sentiments.values())
        })

        fig = px.pie(
            sentiment_df,
            names="Sentiment",
            values="Percentage",
            hole=0.45,
            color="Sentiment",
            color_discrete_map={
                "Positive": "#16a34a",
                "Negative": "#dc2626",
                "Neutral": "#94a3b8",
                "Mixed": "#f59e0b"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with features:

        st.subheader(
            "Feature-wise Positive Sentiment"
        )

        feature_data = []

        for feature, values in analytics[
            "feature_scores"
        ].items():

            feature_data.append({
                "Feature": feature.replace(
                    "_", " "
                ).title(),

                "Positive Percentage": values[
                    "positive_percentage"
                ],

                "Mentions": values["mentions"]
            })

        if feature_data:

            feature_df = pd.DataFrame(
                feature_data
            )

            fig = px.bar(
                feature_df,
                x="Positive Percentage",
                y="Feature",
                orientation="h",
                hover_data=["Mentions"],
                range_x=[0, 100]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info(
                "No specific features were mentioned."
            )

        st.subheader("Common Complaints")

        for complaint, count in analytics[
            "top_complaints"
        ]:

            st.write(
                f"• {complaint.title()} — {count} mentions"
            )

    with ai_report:

        st.subheader("AI Buying Report")

        st.markdown(
            report["recommendation"]
        )

        st.download_button(
            "Download AI Report",
            data=report["recommendation"],
            file_name="mobile_analysis.md",
            mime="text/markdown"
        )

    with raw:

        st.subheader("Individual Review Analysis")

        results_df = pd.DataFrame(
            report["results"]
        )

        st.dataframe(
            results_df,
            use_container_width=True
        )

        st.download_button(
            "Download Analysis CSV",
            data=results_df.to_csv(index=False),
            file_name="review_analysis.csv",
            mime="text/csv"
        )

    st.caption(
        "Recommendations are based on the analyzed "
        "review sample and may not represent all customers."
    )