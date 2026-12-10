
from backend.crawler import crawl_website

website = "https://example.com"

pages = crawl_website(website, max_pages=5)

print("\nWEBSITE CRAWLING RESULTS")
print("-----------------------")

for page in pages:
    print("\nURL:", page["url"])
    print("Status:", page["status_code"])
    print("Internal links:", len(page["internal_links"]))
    print("HTML collected:", len(page["html"]))

    if page["error"]:
        print("Error:", page["error"])

print("\nTotal pages crawled:", len(pages))
