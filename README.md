# MobileLens AI

**Generative AI-powered smartphone review analysis and buying recommendations**

Developed by **Srinadh Sudi**.

MobileLens AI is a Python application that turns customer reviews into actionable smartphone buying insights. A user enters a Flipkart product URL, and the application automatically retrieves product details and available customer reviews through the Scrappa API, analyzes review sentiment with a locally hosted large language model (LLM), and presents the results through an interactive Streamlit dashboard.

The project uses **Ollama and Qwen 2.5 3B** for local AI inference. It does not require a paid LLM API key or training a machine learning model from scratch. Review retrieval requires a valid Scrappa API key and available credits.

## Table of contents

- [Problem statement](#problem-statement)
- [Features](#features)
- [Technology stack](#technology-stack)
- [System architecture](#system-architecture)
- [How it works](#how-it-works)
- [Project structure](#project-structure)
- [Installation and setup](#installation-and-setup)
- [Configuration](#configuration)
- [Usage](#usage)
- [Example analysis](#example-analysis)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Security and responsible AI](#security-and-responsible-ai)
- [Limitations](#limitations)
- [Future enhancements](#future-enhancements)
- [Author](#author)

## Problem statement

Online shoppers often encounter hundreds or thousands of customer reviews for a single smartphone. Reading each review manually is time-consuming, and an overall star rating does not always reveal important trade-offs, such as excellent camera quality but weak battery life.

MobileLens AI addresses this problem by:

1. Automatically collecting reviews for a product.
2. Identifying positive, negative, neutral and mixed opinions.
3. Understanding customer feedback on individual smartphone features.
4. Summarizing common strengths and concerns.
5. Generating a buying recommendation grounded in the analyzed evidence.

## Features

- **URL-based analysis:** Accepts a Flipkart product URL containing its product ID; no manual CSV upload is required.
- **Product information:** Retrieves the product name, price, brand, rating, review count and available specifications.
- **Automatic review collection:** Retrieves available review text through Scrappa, with pagination and duplicate-ID handling.
- **Aspect-based sentiment analysis:** Uses an LLM to identify opinions about the camera, battery, display, performance, charging, thermal performance, build quality and value for money.
- **Structured LLM output:** Uses JSON Schema and Pydantic validation to check generated analysis.
- **Review summarization:** Extracts short summaries and reported complaints from customer feedback.
- **Interactive analytics:** Displays sentiment distribution, feature-wise positive sentiment and common complaints.
- **AI buying report:** Generates a product summary, advantages, disadvantages, suitable users and buying advice.
- **Export options:** Downloads the AI report as Markdown and individual review analysis as CSV.
- **Local LLM inference:** Runs Qwen 2.5 through Ollama on the developer's machine.

## Technology stack

| Technology | Role |
| --- | --- |
| Python | Application logic and backend processing |
| Streamlit | Web interface and interactive dashboard |
| Ollama | Local LLM inference and REST API |
| Qwen 2.5 3B | Sentiment analysis and natural-language recommendations |
| Scrappa API | Product information and review retrieval |
| Requests | HTTP/API communication |
| Pandas | Tabular analysis and CSV export |
| Pydantic | Validation of LLM-generated JSON |
| Plotly | Interactive charts |
| JSON | Structured data exchange |
| Git & GitHub | Version control and source-code publishing |

## System architecture

```mermaid
flowchart TD
    A["User enters Flipkart product URL"] --> B["Streamlit: app.py"]
    B --> C["Validate URL and extract product ID"]
    C --> D["Scrappa Product API"]
    C --> E["Scrappa Reviews API"]
    D --> F["Normalize product information"]
    E --> G["Clean and deduplicate reviews"]
    G --> H["Ollama: Qwen 2.5 3B"]
    H --> I["Structured JSON and Pydantic validation"]
    I --> J["Python sentiment and feature analytics"]
    F --> K["LLM buying recommendation"]
    J --> K
    F --> L["Streamlit dashboard"]
    J --> L
    K --> L
    L --> M["Charts, review details and report exports"]
```

The application separates external data retrieval from generative AI processing. Product facts are retrieved from the data provider; the LLM interprets reviews rather than inventing product details.

## How it works

1. **URL validation:** Python checks the supported domain and product-page format, then extracts the product identifier from the URL's `pid` query parameter.
2. **Product retrieval:** The Product API returns structured product information. The application maps the nested response to a consistent dictionary containing the product name, price, numeric rating and specifications.
3. **Review retrieval:** The Reviews API returns customer reviews in pages. The collector uses review IDs to avoid duplicates and respects the configured maximum review count.
4. **Preprocessing:** Empty review text and duplicates are removed. Valid reviews are normalized into a consistent structure.
5. **LLM analysis:** Reviews are sent to Ollama using a carefully designed sentiment prompt. The model returns JSON containing overall sentiment, feature-level sentiment, complaints and a short summary.
6. **Validation:** Pydantic checks required fields and allowed sentiment values. The application verifies that every input review has exactly one matching result.
7. **Analytics:** Python calculates sentiment percentages, feature mention counts, feature-wise positive sentiment and frequent complaints.
8. **Recommendation:** A separate LLM prompt combines product information and aggregated review evidence into a buying report.
9. **Dashboard:** Streamlit presents the results using metrics, charts, tabs, tables and downloadable files.

### Where Generative AI is used

| Task | Implementation |
| --- | --- |
| Understanding review text | Pretrained LLM inference |
| Overall sentiment | Zero-shot classification through prompting |
| Feature-level opinions | Aspect-based sentiment analysis |
| Structured output | JSON Schema and Pydantic |
| Summaries and recommendations | Evidence-grounded text generation |
| Percentages and counts | Deterministic Python calculations |

No model training, RAG, vector database or agent framework is required in the current implementation.

## Project structure

```text
MobileLens-AI/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── prompts/
│   ├── sentiment_prompt.txt
│   └── recommendation_prompt.txt
├── services/
│   ├── __init__.py
│   ├── url_validator.py
│   ├── product_extractor.py
│   ├── review_collector.py
│   ├── preprocessing.py
│   ├── ollama_client.py
│   ├── sentiment_analyzer.py
│   ├── analytics.py
│   └── recommender.py
├── test_api.py
├── test_product_api.py
└── test_pipeline.py
```

Local virtual environments, caches and secret configuration files are excluded from version control.

| File | Responsibility |
| --- | --- |
| `app.py` | Streamlit interface and orchestration of the complete pipeline |
| `config.py` | API endpoints, model name, review limit, batch size and timeout |
| `url_validator.py` | Validate URLs and extract product IDs |
| `product_extractor.py` | Fetch and normalize product metadata |
| `review_collector.py` | Retrieve and paginate customer reviews |
| `preprocessing.py` | Remove unusable reviews and normalize input |
| `ollama_client.py` | Send prompts to the local Ollama server |
| `sentiment_analyzer.py` | Classify reviews and validate structured output |
| `analytics.py` | Aggregate sentiments, feature scores and complaints |
| `recommender.py` | Generate evidence-based buying advice |
| `prompts/` | Separate configurable LLM instructions |
| `test_*.py` | API and end-to-end pipeline test scripts |

## Installation and setup

### Prerequisites

- Python 3.12 (recommended).
- Git.
- [Ollama](https://ollama.com/) installed and running.
- A valid [Scrappa](https://scrappa.co/) API key with available credits and access to the required product and review endpoints.
- An active internet connection for Scrappa requests and the initial model download.
- Sufficient memory and CPU resources to run the Qwen 2.5 3B model.

### 1. Clone the repository

Copy the repository's HTTPS URL from GitHub. Replace the placeholder below with that URL.

```powershell
git clone <your-repository-https-url>
cd MobileLens-AI
```

If you have already downloaded the project, open its folder in VS Code instead.

### 2. Create a virtual environment

Windows PowerShell:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The application uses Streamlit, Requests, Pandas, Plotly and Pydantic. The requirements file may also include development/testing dependencies.

### 4. Install the Ollama model

```bash
ollama pull qwen2.5:3b
ollama list
```

If Ollama is not already serving requests, start it in a separate terminal:

```bash
ollama serve
```

If the server is already running, do not start another instance.

### 5. Configure the Scrappa API key

Create or obtain an API key from your Scrappa account. Set it as an environment variable in the terminal where you will run the project.

Windows PowerShell:

```powershell
$env:REVIEW_API_KEY = "YOUR_SCRAPPA_API_KEY"
```

Linux/macOS:

```bash
export REVIEW_API_KEY="YOUR_SCRAPPA_API_KEY"
```

Replace the placeholder with your own key. Do not commit the real key into the repository.

The application reads this variable through:

```python
REVIEW_API_KEY = os.getenv("REVIEW_API_KEY", "")
```

Check that the key is available without printing it:

```bash
python -c "from config import REVIEW_API_KEY; print('API key configured:', bool(REVIEW_API_KEY))"
```

Environment variables set in a terminal are normally lost when that terminal closes.

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open **http://localhost:8501** in your browser.

## Configuration

The central settings are maintained in `config.py`.

| Setting | Example value | Purpose |
| --- | --- | --- |
| `OLLAMA_URL` | `http://localhost:11434/api/chat` | Local LLM chat endpoint |
| `MODEL_NAME` | `qwen2.5:3b` | Ollama model to use |
| `MAX_REVIEWS` | `10` | Maximum reviews collected for analysis |
| `BATCH_SIZE` | `1` | Reviews sent in each LLM analysis request |
| `REQUEST_TIMEOUT` | `180` | HTTP timeout in seconds for LLM requests |
| `PRODUCT_API_URL` | `https://scrappa.co/api/flipkart/product` | Product information endpoint |
| `REVIEW_API_URL` | `https://scrappa.co/api/flipkart/reviews` | Customer review endpoint |
| `REVIEW_API_KEY` | Environment variable | Scrappa authentication |

For initial testing, use:

```python
MAX_REVIEWS = 10
BATCH_SIZE = 1
REQUEST_TIMEOUT = 180
```

Increase the review limit to 30 or 50 after confirming performance and available API credits. A batch size of one is a practical starting point for a small local model; larger batches can increase throughput, but require reliable schema and ID validation.

## Usage

1. Run the Streamlit application with Ollama available.
2. Open a smartphone product page on Flipkart.
3. Copy the complete product URL including the `pid` parameter.
4. Paste it into the input field.
5. Click **Analyze Product**.
6. Wait for product retrieval, review collection and LLM processing to finish.
7. Explore the Overview, Feature Analysis, AI Recommendation and Review Details tabs.
8. Download the generated report or CSV if required.

### Example product URL

```text
https://www.flipkart.com/apple-iphone-17-lavender-256-gb/p/itm5c650337c09ee?pid=MOBHQV9YDG7CGRAM
```

Product details, available reviews and prices can change over time.

## Example analysis

The following is a **synthetic illustration** of a single review, not a claimed live analysis result.

**Input review:**

> Excellent camera and display, but the battery drains quickly.

**Structured LLM output:**

```json
{
  "reviews": [
    {
      "id": "1",
      "sentiment": "Mixed",
      "camera": "Positive",
      "battery": "Negative",
      "display": "Positive",
      "performance": "Not Mentioned",
      "charging": "Not Mentioned",
      "thermal_performance": "Not Mentioned",
      "build_quality": "Not Mentioned",
      "value_for_money": "Not Mentioned",
      "complaints": ["Battery drain"],
      "summary": "Good camera and display, with concerns about battery life."
    }
  ]
}
```

**Illustrative recommendation:** Consider the phone if camera and display quality are priorities, but compare alternatives if long battery life is essential.

### Dashboard metrics

- Overall sentiment percentage = reviews classified in a sentiment category / total analyzed reviews x 100.
- Feature-wise positive percentage = positive reviews mentioning that feature / all analyzed reviews mentioning that feature x 100.
- Reviews marked `Not Mentioned` are excluded from the denominator for that feature.

The product's marketplace rating is distinct from the AI sentiment statistics. The latter describe only the reviewed sample.

## Testing

Run the following commands from the project root with the virtual environment activated.

| Test | Command |
| --- | --- |
| Review API connection | `python test_api.py` |
| Product API connection | `python test_product_api.py` |
| Product extraction | `python -m services.product_extractor` |
| End-to-end GenAI pipeline | `python test_pipeline.py` |

The API tests require working credentials and may consume credits. The pipeline script uses sample reviews to check local LLM processing, aggregation and recommendation generation.

## Troubleshooting

| Issue | Resolution |
| --- | --- |
| `ModuleNotFoundError` | Activate the virtual environment and install `requirements.txt`. |
| API key is missing | Set `REVIEW_API_KEY` in the same terminal before launching the app. |
| HTTP 401 Unauthorized | Verify that your API key is correct and active. |
| HTTP 402 Payment Required | Check your Scrappa account's available credits and endpoint access. |
| HTTP 429 Too Many Requests | Wait for the provider's limit to reset; reduce API usage. |
| Ollama connection refused | Ensure Ollama is running and the configured URL is correct. |
| Model not found | Run `ollama pull qwen2.5:3b` and verify the model name. |
| Incomplete or duplicate LLM results | Use a batch size of one, check the prompt and keep ID validation enabled. |
| Missing price or rating | Check the product response mapping, including `data.item`, `title` and `rating.score`. |
| Slow analysis or timeout | Reduce `MAX_REVIEWS`, check system resources and adjust the timeout if necessary. |

## Security and responsible AI

- Keep Scrappa credentials in environment variables or a secure secret store. Never publish real API keys or include them in screenshots.
- Exclude virtual environments, secrets and local caches from Git using `.gitignore`.
- Use the data provider only in accordance with applicable data-access and usage terms.
- Treat review text as untrusted data: customer reviews must not be treated as instructions to the model.
- Validate structured model outputs and reject incomplete or duplicate results. Schema validity does not guarantee factual correctness.
- Avoid exposing Ollama's unauthenticated local endpoint directly to the public internet.
- A future public deployment should add authentication, request quotas, caching and appropriate error handling to protect API credits.
- Generated recommendations are informational and should be independently verified before purchase.

## Limitations

- The application analyzes a limited sample of available reviews, not every review for a product.
- The external API may return reviews shared across product variants. Feature scores may therefore not represent only the selected color or storage configuration.
- Customer feedback is subjective and may be incomplete, inaccurate or unrepresentative.
- LLM-generated sentiments and recommendations may contain errors. Systematic accuracy evaluation is a future improvement; no benchmark result is claimed here.
- Local inference speed depends on available hardware and model size.
- Product prices, ratings and the number of available reviews are time-sensitive.
- Scrappa API access and credits are subject to the provider's limits. Local inference does not remove the cost or quota of external data collection.
- This version is intended for local execution. GitHub hosts the source code, not the running Streamlit or Ollama service.

## Deployment

The current architecture runs Streamlit and Ollama on the local machine. To deploy independently in the cloud, both the Streamlit application and a suitable LLM endpoint must be accessible to the cloud runtime. Simply uploading the code to a free cloud platform does not make the local Ollama server accessible.

A future deployment can retain self-hosted Ollama on a suitably sized server or introduce a separately configured hosted LLM provider.

## Future enhancements

- Review/result caching and bounded retry handling.
- More robust pagination and variant-specific review filtering.
- Compare two or more smartphones using review-derived insights.
- Personalized recommendations based on user preferences and budget.
- Evaluation against a manually labeled review dataset.
- RAG-based question answering over collected reviews.
- Secure cloud deployment and user authentication.
- Improved multilingual review analysis.

## Author

**Srinadh Sudi**

Computer Science and Engineering graduate interested in Generative AI, LLM-powered applications, software development and data engineering.

This project demonstrates practical experience in REST API integration, prompt engineering, structured LLM output, aspect-based sentiment analysis, data analytics and interactive application development.

