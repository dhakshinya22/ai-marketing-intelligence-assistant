
def calculate_seo_score(page_results, link_results):
    """Calculate individual SEO metric scores and overall score."""

    if not page_results:
        raise ValueError("No pages available for SEO scoring.")

    weights = {
        "title": 20,
        "meta_description": 20,
        "broken_internal_links": 20,
        "h1": 20,
        "image_alt_text": 20
    }

    total_pages = len(page_results)

    # 1. Title score
    title_passed = sum(
        1 for page in page_results
        if page["title"]["status"] == "PASS"
    )
    title_score = (title_passed / total_pages) * 100

    # 2. Meta description score
    meta_passed = sum(
        1 for page in page_results
        if page["meta_description"]["status"] == "PASS"
    )
    meta_score = (meta_passed / total_pages) * 100

    # 3. Broken internal links score
    checked_links = link_results["checked_count"]
    broken_links = link_results["broken_count"]
    check_errors = len(link_results.get("check_errors", []))

    successfully_checked = checked_links - check_errors

    if successfully_checked <= 0:
        link_score = None
    else:
        link_score = (
            (successfully_checked - broken_links)
            / successfully_checked
        ) * 100

    # 4. H1 heading score
    h1_passed = sum(
        1 for page in page_results
        if page["h1"]["status"] == "PASS"
    )
    h1_score = (h1_passed / total_pages) * 100

    # 5. Image alt text score
    total_images = sum(
        page["images"]["total"] for page in page_results
    )

    missing_alt = sum(
        page["images"]["missing_alt"] for page in page_results
    )

    if total_images == 0:
        image_score = None
    else:
        image_score = (
            (total_images - missing_alt) / total_images
        ) * 100

    metric_scores = {
        "title": title_score,
        "meta_description": meta_score,
        "broken_internal_links": link_score,
        "h1": h1_score,
        "image_alt_text": image_score
    }

    # Calculate overall weighted score
    applicable_weight = sum(
        weights[name]
        for name, score in metric_scores.items()
        if score is not None
    )

    weighted_total = sum(
        score * weights[name]
        for name, score in metric_scores.items()
        if score is not None
    )

    overall_score = round(
        weighted_total / applicable_weight, 2
    )

    # Format individual metric scores
    formatted_metrics = {}

    for name, score in metric_scores.items():

        if score is None:
            formatted_metrics[name] = {
                "score": None,
                "weight": weights[name],
                "status": "N/A"
            }
        else:
            formatted_metrics[name] = {
                "score": round(score, 2),
                "weight": weights[name],
                "status": "PASS" if score >= 80 else "FAIL"
            }

    # Overall rating
    if overall_score >= 80:
        rating = "Good"
    elif overall_score >= 60:
        rating = "Needs Improvement"
    else:
        rating = "Poor"

    return {
        "overall_score": overall_score,
        "rating": rating,
        "total_pages": total_pages,
        "metrics": formatted_metrics
    }
