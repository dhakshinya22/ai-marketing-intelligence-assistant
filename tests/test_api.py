
from fastapi.testclient import TestClient
from unittest.mock import patch

from backend.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "message" in response.json()


def test_invalid_website_url():
    response = client.post(
        "/analyze",
        json={"website_url": "not-a-valid-url"}
    )

    assert response.status_code == 422


def test_missing_website_url():
    response = client.post(
        "/analyze",
        json={}
    )

    assert response.status_code == 422


@patch("backend.main.generate_recommendations")
@patch("backend.main.check_crawl_files")
@patch("backend.main.check_broken_internal_links")
@patch("backend.main.analyze_page")
@patch("backend.main.crawl_website")
def test_successful_analysis(
    mock_crawl,
    mock_analyze,
    mock_links,
    mock_crawl_files,
    mock_ai
):
    mock_crawl.return_value = [
        {
            "url": "https://example.com",
            "status_code": 200,
            "html": "<html><body>Test</body></html>",
            "internal_links": [],
            "error": None
        }
    ]

    mock_analyze.return_value = {
        "url": "https://example.com",
        "title": {"value": "A test title for the website SEO audit", "length": 38, "status": "PASS"},
        "meta_description": {"value": "This is a sample meta description that is long enough for a test.", "length": 65, "status": "FAIL"},
        "h1": {"count": 1, "status": "PASS"},
        "images": {"total": 0, "missing_alt": 0, "status": "N/A"}
    }

    mock_links.return_value = {
        "checked_count": 0,
        "broken_count": 0,
        "broken_links": [],
        "check_errors": [],
        "status": "PASS"
    }

    mock_crawl_files.return_value = {
        "robots.txt": {"status_code": 200, "accessible": True},
        "sitemap.xml": {"status_code": 200, "accessible": True}
    }

    mock_ai.return_value = {
        "source": "rule_based_fallback",
        "recommendations": ["Improve the meta description."]
    }

    response = client.post(
        "/analyze",
        json={"website_url": "https://example.com"}
    )

    assert response.status_code == 200

    result = response.json()

    assert result["website_url"].rstrip("/") == "https://example.com"
    assert result["pages_analyzed"] == 1
    assert "seo_score" in result
    assert "ai_recommendations" in result
    assert result["ai_recommendations"]["source"] == "rule_based_fallback"


@patch("backend.main.crawl_website")
def test_no_pages_found(mock_crawl):
    mock_crawl.return_value = []

    response = client.post(
        "/analyze",
        json={"website_url": "https://example.com"}
    )

    assert response.status_code == 422


@patch("backend.main.crawl_website")
def test_no_accessible_html_pages(mock_crawl):
    mock_crawl.return_value = [
        {
            "url": "https://example.com",
            "status_code": 503,
            "html": "",
            "internal_links": [],
            "error": None
        }
    ]

    response = client.post(
        "/analyze",
        json={"website_url": "https://example.com"}
    )

    assert response.status_code == 422
