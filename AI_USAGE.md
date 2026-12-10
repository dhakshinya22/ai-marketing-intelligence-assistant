
# AI Usage Disclosure

AI assistance was used during development to understand
requirements, plan the project structure, generate initial
implementation suggestions, debug errors, and improve
documentation.

## AI-Assisted Areas

- Project structure and implementation planning.
- Python code suggestions for crawling and SEO analysis.
- API and Streamlit implementation guidance.
- Test-case suggestions and debugging.
- Documentation preparation.
- Integration of Groq for SEO recommendations.

## Human Verification

The implementation was run locally and tested using Pytest.
Errors encountered during development were investigated
and corrected.

The automated test suite completed with 27 passing tests.

## Separation of Responsibilities

The crawler and Python scoring module calculate SEO metrics
and the overall score.

The LLM only generates recommendations from the structured
analysis results. It does not determine the numerical score.

## Limitations

AI-generated code and recommendations were reviewed and
tested during development. AI-generated recommendations
may require human review before implementation.
