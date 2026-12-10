
# Technical Decisions

## 1. Python

Python was selected because of its libraries for web crawling,
HTML parsing, API development, and AI integration.

## 2. FastAPI

FastAPI was selected to provide a structured REST API with
request validation and automatic API documentation.

## 3. Streamlit

Streamlit was selected to build a simple interactive interface
without requiring a separate frontend framework.

## 4. BeautifulSoup and Requests

Requests handles HTTP communication, while BeautifulSoup
extracts SEO-related elements from HTML pages.

## 5. SEO Scoring

Metric scores are calculated using deterministic Python logic.
AI is not responsible for calculating or modifying the score.

## 6. Groq API

Groq is used to generate prioritized recommendations based
on structured crawler output.

A rule-based fallback is provided when the AI service is
unavailable.

## 7. Testing

Pytest and FastAPI TestClient are used to validate functionality.
External requests and AI calls are mocked where appropriate.
