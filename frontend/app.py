
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/analyze"

st.set_page_config(
    page_title="AI Marketing Intelligence Assistant",
    page_icon="📊",
    layout="wide"
)

st.title("AI Marketing Intelligence Assistant")
st.write(
    "Analyze your website's SEO performance and identify "
    "areas that need improvement."
)

website_url = st.text_input(
    "Enter your website URL",
    placeholder="https://example.com"
)

if st.button("Analyze Website"):

    if not website_url.strip():
        st.error("Please enter a website URL.")

    else:
        with st.spinner("Crawling and analyzing website..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"website_url": website_url.strip()},
                    timeout=180
                )

                if response.status_code == 200:
                    data = response.json()

                    st.success("Website analysis completed!")

                    # Overall SEO score
                    score = data["seo_score"]["overall_score"]
                    rating = data["seo_score"]["rating"]

                    col1, col2, col3 = st.columns(3)

                    col1.metric("Overall SEO Score", f"{score}/100")
                    col2.metric("SEO Rating", rating)
                    col3.metric(
                        "Pages Analyzed",
                        data["pages_analyzed"]
                    )

                    st.divider()

                    # Metric scores
                    st.subheader("SEO Metric Scores")

                    metrics = data["seo_score"]["metrics"]

                    for name, details in metrics.items():
                        metric_name = name.replace("_", " ").title()

                        if details["score"] is None:
                            st.info(f"{metric_name}: Not applicable")
                        else:
                            st.write(
                                f"**{metric_name}:** "
                                f"{details['score']}% "
                                f"({details['status']})"
                            )

                    st.divider()

                    # Page-level analysis
                    st.subheader("Page-wise SEO Analysis")

                    for page in data["page_analysis"]:
                        with st.expander(page["url"]):

                            st.write("**Title:**", page["title"]["value"])
                            st.write(
                                "**Title Length:**",
                                page["title"]["length"]
                            )
                            st.write(
                                "**Title Status:**",
                                page["title"]["status"]
                            )

                            st.write(
                                "**Meta Description:**",
                                page["meta_description"]["value"]
                            )
                            st.write(
                                "**Meta Description Length:**",
                                page["meta_description"]["length"]
                            )
                            st.write(
                                "**Meta Description Status:**",
                                page["meta_description"]["status"]
                            )

                            st.write(
                                "**H1 Count:**",
                                page["h1"]["count"]
                            )
                            st.write(
                                "**Image Count:**",
                                page["images"]["total"]
                            )
                            st.write(
                                "**Images Missing Alt:**",
                                page["images"]["missing_alt"]
                            )

                    st.divider()

                    # Broken links
                    st.subheader("Broken Internal Links")

                    broken = data["broken_internal_links"]["broken_links"]

                    if broken:
                        st.error(f"{len(broken)} broken links found.")

                        st.dataframe(broken, use_container_width=True)
                    else:
                        st.success("No broken internal links found.")

                    # Crawlability
                    st.subheader("Crawlability")

                    st.json(data["crawlability"])
                    st.divider()

                    st.subheader("AI-Generated SEO Recommendations")

                    ai_data = data["ai_recommendations"]

                    if ai_data["source"] == "groq_llm":
                        st.success("Recommendations generated using AI.")
                    else:
                        st.info("Using rule-based recommendations.")

                    st.markdown(ai_data["recommendations"])

                    if ai_data.get("message"):
                        st.caption(ai_data["message"])
                    # Full JSON response
                    with st.expander("View Complete JSON Report"):
                        st.json(data)

                else:
                    st.error(
                        f"API Error ({response.status_code}): "
                        f"{response.text}"
                    )

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to the backend. "
                    "Start the FastAPI server first."
                )

            except requests.exceptions.Timeout:
                st.error(
                    "The analysis took too long. "
                    "Try again with another website."
                )

            except Exception as error:
                st.error(f"Unexpected error: {error}")
