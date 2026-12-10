
import os
import json

from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def generate_recommendations(
    score_results,
    page_results,
    link_results,
    crawl_file_results
):
    """
    Generate prioritized SEO recommendations using an LLM.
    The LLM explains crawler results; it never calculates scores.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return {
            "source": "rule_based_fallback",
            "recommendations": [
                "Add or improve page titles and meta descriptions that fail the recommended length checks.",
                "Fix broken internal links reported by the crawler.",
                "Ensure each page has exactly one H1 heading.",
                "Add descriptive alt attributes to images that are missing them.",
                "Check that robots.txt and sitemap.xml are accessible."
            ],
            "message": "Add GROQ_API_KEY to .env to enable AI recommendations."
        }

    # Send structured crawler results, not raw website content.
    analysis_data = {
        "seo_score": score_results,
        "page_analysis": page_results,
        "broken_internal_links": link_results,
        "crawlability": crawl_file_results
    }

    prompt = f"""
You are an SEO analyst.

Analyze the following website audit results and provide
a short, prioritized list of practical recommendations.

Rules:
1. Use only the supplied audit results.
2. Do not calculate, change, or invent any SEO scores or metrics.
3. Do not claim that an issue exists unless the data shows it.
4. Prioritize critical problems first.
5. Explain briefly why each recommendation matters to the business.
6. Give clear actions that a website owner can take.
7. Return 3 to 5 recommendations.
8. Keep the language simple and professional.

Website audit data:
{json.dumps(analysis_data, indent=2)}

Format:
1. Priority: High/Medium/Low
   Issue:
   Recommended action:
   Business impact:
"""

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You provide practical SEO recommendations based strictly on supplied audit data."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        recommendations = response.choices[0].message.content

        return {
            "source": "groq_llm",
            "recommendations": recommendations
        }

    except Exception as error:
        return {
            "source": "rule_based_fallback",
            "recommendations": [
                "Review pages with title or meta description failures.",
                "Fix the broken internal links identified by the crawler.",
                "Review H1 heading structure and missing image alt attributes.",
                "Check robots.txt and sitemap.xml accessibility."
            ],
            "message": f"AI service unavailable: {str(error)}"
        }
