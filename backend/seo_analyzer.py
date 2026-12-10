
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

from backend.crawler import is_internal_url


def analyze_page(url, html):
    """Analyse SEO elements of one webpage."""

    soup = BeautifulSoup(html, "html.parser")

    # 1. Title tag analysis
    title_tag = soup.find("title")

    title = title_tag.get_text(strip=True) if title_tag else ""
    title_length = len(title)

    title_pass = 30 <= title_length <= 60

    # 2. Meta description analysis
    meta_tag = soup.find(
        "meta",
        attrs={"name": lambda value: value and value.lower() == "description"}
    )

    description = ""

    if meta_tag and meta_tag.get("content"):
        description = meta_tag["content"].strip()

    description_length = len(description)

    description_pass = 70 <= description_length <= 160

    # 3. H1 heading analysis
    h1_tags = soup.find_all("h1")
    h1_count = len(h1_tags)

    h1_pass = h1_count == 1

    # 4. Image alt text analysis
    images = soup.find_all("img")

    total_images = len(images)

    missing_alt = sum(
        1 for image in images
        if not image.has_attr("alt")
    )

    if total_images == 0:
        alt_status = "N/A"
    else:
        alt_status = "PASS" if missing_alt == 0 else "FAIL"

    # Return all SEO findings
    return {
        "url": url,

        "title": {
            "value": title,
            "length": title_length,
            "status": "PASS" if title_pass else "FAIL"
        },

        "meta_description": {
            "value": description,
            "length": description_length,
            "status": "PASS" if description_pass else "FAIL"
        },

        "h1": {
            "count": h1_count,
            "status": "PASS" if h1_pass else "FAIL"
        },

        "images": {
            "total": total_images,
            "missing_alt": missing_alt,
            "status": alt_status
        }
    }


def check_broken_internal_links(pages, timeout=5):
    """Check internal links for HTTP 4xx and 5xx errors."""

    broken_links = []
    checked_links = set()
    check_errors = []

    for page in pages:

        source_url = page["url"]
        base_domain = urlparse(source_url).netloc.lower()

        for link in page.get("internal_links", []):

            if link in checked_links:
                continue

            checked_links.add(link)

            if not is_internal_url(link, base_domain):
                continue

            try:
                response = requests.get(
                    link,
                    timeout=timeout,
                    allow_redirects=True,
                    headers={"User-Agent": "MarketingSEOAuditor/1.0"}
                )

                if 400 <= response.status_code <= 599:
                    broken_links.append({
                        "link": link,
                        "found_on": source_url,
                        "status_code": response.status_code
                    })

            except requests.RequestException as error:
                check_errors.append({
                    "link": link,
                    "found_on": source_url,
                    "error": str(error)
                })

    return {
        "checked_count": len(checked_links),
        "broken_count": len(broken_links),
        "broken_links": broken_links,
        "check_errors": check_errors,
        "status": "PASS" if not broken_links else "FAIL"
    }


def check_crawl_files(base_url, timeout=5):
    """Check whether robots.txt and sitemap.xml are accessible."""

    base_url = base_url.rstrip("/")

    results = {}

    for filename in ["robots.txt", "sitemap.xml"]:

        file_url = f"{base_url}/{filename}"

        try:
            response = requests.get(file_url, timeout=timeout)

            results[filename] = {
                "url": file_url,
                "status_code": response.status_code,
                "accessible": response.status_code == 200
            }

        except requests.RequestException as error:

            results[filename] = {
                "url": file_url,
                "status_code": None,
                "accessible": False,
                "error": str(error)
            }

    return results
