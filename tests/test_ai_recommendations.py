
from unittest.mock import patch

from backend.ai_recommendations import generate_recommendations


def test_fallback_when_api_key_missing():
    with patch("backend.ai_recommendations.os.getenv", return_value=None):

        result = generate_recommendations(
            score_results={},
            page_results=[],
            link_results={},
            crawl_file_results={}
        )

    assert result["source"] == "rule_based_fallback"
    assert len(result["recommendations"]) >= 3
    assert "message" in result


@patch("backend.ai_recommendations.Groq")
@patch("backend.ai_recommendations.os.getenv")
def test_ai_recommendations_generated(mock_getenv, mock_groq):

    mock_getenv.return_value = "test-api-key"

    mock_client = mock_groq.return_value

    mock_client.chat.completions.create.return_value.choices = [
        type(
            "Choice",
            (),
            {
                "message": type(
                    "Message",
                    (),
                    {"content": "1. Priority: High\nFix broken links."}
                )()
            }
        )()
    ]

    result = generate_recommendations(
        score_results={"overall_score": 75},
        page_results=[],
        link_results={},
        crawl_file_results={}
    )

    assert result["source"] == "groq_llm"
    assert "Fix broken links" in result["recommendations"]
