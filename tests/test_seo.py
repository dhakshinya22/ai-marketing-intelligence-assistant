
import pytest
from unittest.mock import patch, Mock

from backend.seo_analyzer import (
    analyze_page,
    check_broken_internal_links,
    check_crawl_files
)


def test_title_and_meta_description():

    html = """
    <html>
        <head>
            <title>This is a sample SEO title for testing</title>
            <meta name="description"
            content="This is a sample meta description written to test the SEO analyzer and its character length validation.">
        </head>
        <body>
            <h1>Welcome</h1>
        </body>
    </html>
    """

    result = analyze_page("https://example.com", html)

    assert result["title"]["status"] == "PASS"
    assert result["meta_description"]["status"] == "PASS"


def test_missing_title_and_description():

    html = """
    <html>
        <body>
            <h1>Welcome</h1>
        </body>
    </html>
    """

    result = analyze_page("https://example.com", html)

    assert result["title"]["status"] == "FAIL"
    assert result["meta_description"]["status"] == "FAIL"


def test_h1_heading_count():

    html = """
    <html>
        <body>
            <h1>Heading One</h1>
            <h1>Heading Two</h1>
        </body>
    </html>
    """

    result = analyze_page("https://example.com", html)

    assert result["h1"]["count"] == 2
    assert result["h1"]["status"] == "FAIL"


def test_missing_image_alt():

    html = """
    <html>
        <body>
            <img src="image1.jpg" alt="Product image">
            <img src="image2.jpg">
        </body>
    </html>
    """

    result = analyze_page("https://example.com", html)

    assert result["images"]["total"] == 2
    assert result["images"]["missing_alt"] == 1
    assert result["images"]["status"] == "FAIL"


def test_no_images():

    html = """
    <html>
        <body>
            <h1>Welcome</h1>
        </body>
    </html>
    """

    result = analyze_page("https://example.com", html)

    assert result["images"]["total"] == 0
    assert result["images"]["status"] == "N/A"


@patch("backend.seo_analyzer.requests.get")
def test_broken_internal_link(mock_get):

    mock_response = Mock()
    mock_response.status_code = 404

    mock_get.return_value = mock_response

    pages = [{
        "url": "https://example.com",
        "internal_links": [
            "https://example.com/missing"
        ]
    }]

    result = check_broken_internal_links(pages)

    assert result["broken_count"] == 1
    assert result["status"] == "FAIL"


@patch("backend.seo_analyzer.requests.get")
def test_crawl_files(mock_get):

    mock_response = Mock()
    mock_response.status_code = 200

    mock_get.return_value = mock_response

    result = check_crawl_files("https://example.com")

    assert result["robots.txt"]["accessible"] is True
    assert result["sitemap.xml"]["accessible"] is True
