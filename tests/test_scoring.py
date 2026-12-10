
import pytest

from backend.scoring import calculate_seo_score


def create_page(title="PASS", meta="PASS", h1="PASS",
                total_images=2, missing_alt=0):

    return {
        "title": {"status": title},
        "meta_description": {"status": meta},
        "h1": {"status": h1},
        "images": {
            "total": total_images,
            "missing_alt": missing_alt
        }
    }


def create_links(checked=10, broken=0, errors=0):

    return {
        "checked_count": checked,
        "broken_count": broken,
        "check_errors": [{} for _ in range(errors)]
    }


def test_perfect_seo_score():

    pages = [create_page(), create_page()]

    links = create_links()

    result = calculate_seo_score(pages, links)

    assert result["overall_score"] == 100
    assert result["rating"] == "Good"


def test_poor_seo_score():

    pages = [
        create_page("FAIL", "FAIL", "FAIL", 2, 2),
        create_page("FAIL", "FAIL", "FAIL", 2, 2)
    ]

    links = create_links(10, 10)

    result = calculate_seo_score(pages, links)

    assert result["overall_score"] == 0
    assert result["rating"] == "Poor"


def test_partial_seo_score():

    pages = [
        create_page("PASS", "PASS", "PASS", 2, 0),
        create_page("FAIL", "FAIL", "FAIL", 2, 2)
    ]

    links = create_links(10, 5)

    result = calculate_seo_score(pages, links)

    assert result["overall_score"] == 50
    assert result["rating"] == "Poor"


def test_no_images():

    pages = [
        create_page(total_images=0, missing_alt=0)
    ]

    links = create_links()

    result = calculate_seo_score(pages, links)

    assert result["metrics"]["image_alt_text"]["status"] == "N/A"
    assert result["overall_score"] == 100


def test_no_internal_links():

    pages = [create_page()]

    links = create_links(0, 0)

    result = calculate_seo_score(pages, links)

    assert result["metrics"]["broken_internal_links"]["status"] == "N/A"
    assert result["overall_score"] == 100


def test_no_pages():

    with pytest.raises(ValueError):
        calculate_seo_score([], create_links())


def test_network_errors_excluded():

    pages = [create_page()]

    links = create_links(
        checked=10,
        broken=2,
        errors=3
    )

    result = calculate_seo_score(pages, links)

    assert result["metrics"]["broken_internal_links"]["score"] == round(
        (5 / 7) * 100, 2
    )
