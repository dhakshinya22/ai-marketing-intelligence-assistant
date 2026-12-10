
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urldefrag


def normalize_url(url):
    """Remove fragments and normalize a URL."""
    url, _ = urldefrag(url)
    return url.rstrip("/")


def is_internal_url(url, base_domain):
    """Check whether a URL belongs to the same domain."""
    parsed = urlparse(url)

    return (
        parsed.scheme in ("http", "https")
        and parsed.netloc.lower() == base_domain.lower()
    )


def crawl_website(start_url, max_pages=10, timeout=10):
    """Crawl internal pages of a website."""

    parsed_start = urlparse(start_url)

    if parsed_start.scheme not in ("http", "https") or not parsed_start.netloc:
        raise ValueError("Please enter a valid HTTP or HTTPS website URL.")

    base_domain = parsed_start.netloc.lower()

    visited = set()
    pages = []
    pending = [normalize_url(start_url)]

    while pending and len(visited) < max_pages:

        current_url = pending.pop(0)

        if current_url in visited:
            continue

        visited.add(current_url)

        try:
            response = requests.get(
                current_url,
                timeout=timeout,
                headers={"User-Agent": "MarketingSEOAuditor/1.0"}
            )

            final_url = normalize_url(response.url)

            # Do not follow redirects outside the original domain.
            if not is_internal_url(final_url, base_domain):
                continue

            page_data = {
                "url": current_url,
                "status_code": response.status_code,
                "html": "",
                "internal_links": [],
                "error": None
            }

            if response.status_code == 200:
                content_type = response.headers.get(
                    "Content-Type", ""
                ).lower()

                if "text/html" in content_type:
                    page_data["html"] = response.text

                    soup = BeautifulSoup(response.text, "html.parser")

                    for tag in soup.find_all("a", href=True):

                        link = urljoin(current_url, tag["href"])
                        link = normalize_url(link)

                        if is_internal_url(link, base_domain):
                            page_data["internal_links"].append(link)

                            if link not in visited and link not in pending:
                                pending.append(link)

            pages.append(page_data)

        except requests.RequestException as error:
            pages.append({
                "url": current_url,
                "status_code": None,
                "html": "",
                "internal_links": [],
                "error": str(error)
            })

    return pages
