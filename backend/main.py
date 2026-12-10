
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from backend.ai_recommendations import generate_recommendations
from backend.crawler import crawl_website
from backend.seo_analyzer import (
    analyze_page,
    check_broken_internal_links,
    check_crawl_files
)
from backend.scoring import calculate_seo_score

app = FastAPI(
    title="AI Marketing Intelligence Assistant",
    description="An API for website SEO analysis",
    version="1.0.0"
)


class WebsiteRequest(BaseModel):
    website_url: HttpUrl


@app.get("/")
def home():
    return {
        "message": "AI Marketing Intelligence Assistant API is running"
    }


@app.post("/analyze")
def analyze_website(request: WebsiteRequest):

    website_url = str(request.website_url)

    try:
        # Step 1: Crawl website
        crawled_pages = crawl_website(
            website_url,
            max_pages=10
        )

        if not crawled_pages:
            raise HTTPException(
                status_code=422,
                detail="No pages could be crawled."
            )

        # Step 2: Analyze SEO of each page
        page_results = []

        for page in crawled_pages:
            if page["status_code"] == 200 and page["html"]:
                result = analyze_page(
                    page["url"],
                    page["html"]
                )
                page_results.append(result)

        if not page_results:
            raise HTTPException(
                status_code=422,
                detail="No accessible HTML pages found."
            )

        # Step 3: Check broken internal links
        link_results = check_broken_internal_links(
            crawled_pages
        )

        # Step 4: Check robots.txt and sitemap.xml
        crawl_file_results = check_crawl_files(
            website_url
        )

        # Step 5: Calculate SEO score
        score_results = calculate_seo_score(
            page_results,
            link_results
        )
        recommendations = generate_recommendations(
            score_results,
            page_results,
            link_results,
            crawl_file_results
        )

        # Step 6: Return structured JSON
        return {
            "website_url": website_url,
            "pages_crawled": len(crawled_pages),
            "pages_analyzed": len(page_results),
            "seo_score": score_results,
            "page_analysis": page_results,
            "broken_internal_links": link_results,
            "crawlability": crawl_file_results,
            "ai_recommendations": recommendations
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(error)}"
        )
