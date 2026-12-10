
import pytest
from unittest.mock import patch, Mock

from backend.crawler import (
    normalize_url,
    is_internal_url,
    crawl_website
)


def test_normalize_url():
    assert normalize_url("https://example.com/page#about") == \
        "https://example.com/page"


def test_internal_url():
    assert is_internal_url(
        "https://example.com/about",
        "example.com"
    )


def test_external_url():
    assert not is_internal_url(
        "https://google.com",
        "example.com"
    )


def test_invalid_url():
    with pytest.raises(ValueError):
        crawl_website("invalid-url")


@patch("backend.crawler.requests.get")
def test_successful_crawl(mock_get):

    mock_response = Mock()

    mock_response.status_code = 200
    mock_response.url = "https://example.com"
    mock_response.text = """
        <html>
            <title>Example</title>
            <a href="/about">About</a>
        </html>
    """
    mock_response.headers = {
        "Content-Type": "text/html"
    }

    mock_get.return_value = mock_response

    pages = crawl_website(
        "https://example.com",
        max_pages=1
    )

    assert len(pages) == 1
    assert pages[0]["status_code"] == 200
    assert "https://example.com/about" in pages[0]["internal_links"]
