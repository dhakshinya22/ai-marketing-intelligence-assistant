
# AI Marketing Intelligence Assistant

An AI-powered website SEO auditing application that crawls a
website, evaluates important SEO metrics, calculates an overall
SEO score, and generates prioritized recommendations.

## Features

- Website crawling using Python Requests and BeautifulSoup.
- Title tag and meta description analysis.
- Broken internal link detection.
- H1 heading structure analysis.
- Image alt text validation.
- robots.txt and sitemap.xml accessibility checks.
- Automated SEO scoring.
- AI-generated SEO recommendations using Groq.
- Rule-based fallback when the AI service is unavailable.
- FastAPI backend and Streamlit frontend.

## Technology Stack

- Python
- FastAPI
- Streamlit
- Requests
- BeautifulSoup
- Groq API
- Pytest

## Project Structure

```text
ai-marketing-intelligence-assistant/
│
├── backend/
│   ├── main.py
│   ├── crawler.py
│   ├── seo_analyzer.py
│   ├── scoring.py
│   └── ai_recommendations.py
│
├── frontend/
│   └── app.py
│
├── tests/
│   ├── test_api.py
│   ├── test_crawler.py
│   ├── test_seo.py
│   ├── test_scoring.py
│   └── test_ai_recommendations.py
│
├── README.md
├── RESULTS.md
├── DECISIONS.md
├── AI_USAGE.md
├── requirements.txt
└── .env.example
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-marketing-intelligence-assistant
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_api_key
```

The application also supports rule-based recommendations
when the API key is unavailable.

## Running the Application

Start the backend:

```bash
uvicorn backend.main:app --reload
```

Start the frontend in another terminal:

```bash
streamlit run frontend/app.py
```

Open:

http://localhost:8501

API documentation:

http://127.0.0.1:8000/docs

## Running Tests

```bash
python -m pytest -v
```

## Limitations

- The crawler analyzes a limited number of pages.
- JavaScript-rendered content may not be detected.
- Some websites may block automated requests.
- SEO checks use rule-based thresholds and do not guarantee search rankings.
- AI recommendations depend on the availability of the Groq API.

## Author

Developed as an AI-assisted software engineering assignment.
