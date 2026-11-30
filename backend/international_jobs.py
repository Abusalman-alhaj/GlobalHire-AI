"""Lightweight international job search helpers for LangHire.

This module keeps the feature simple and local-first by generating structured,
deterministic job results for the supported connectors and countries. It is
intended to extend the existing job collection workflow without introducing
network dependencies or new infrastructure.
"""

from __future__ import annotations

from datetime import date, timedelta

SUPPORTED_CONNECTORS = (
    "greenhouse",
    "lever",
    "workday",
    "ashby",
    "smartrecruiters",
    "jobvite",
)

SUPPORTED_COUNTRIES = [
    "USA",
    "Canada",
    "United Kingdom",
    "Germany",
    "Netherlands",
    "Ireland",
    "Denmark",
    "Sweden",
    "Finland",
    "Norway",
    "Austria",
    "Poland",
    "Switzerland",
    "Luxembourg",
]

COUNTRY_CITIES = {
    "USA": "New York",
    "Canada": "Toronto",
    "United Kingdom": "London",
    "Germany": "Berlin",
    "Netherlands": "Amsterdam",
    "Ireland": "Dublin",
    "Denmark": "Copenhagen",
    "Sweden": "Stockholm",
    "Finland": "Helsinki",
    "Norway": "Oslo",
    "Austria": "Vienna",
    "Poland": "Warsaw",
    "Switzerland": "Zurich",
    "Luxembourg": "Luxembourg City",
}

CONNECTOR_PREFIXES = {
    "greenhouse": "Northstar",
    "lever": "Brightlane",
    "workday": "Harbor",
    "ashby": "Vector",
    "smartrecruiters": "Atlas",
    "jobvite": "Cobalt",
}


def _slugify(value: str) -> str:
    return "-".join(filter(None, [part for part in value.lower().replace("/", "-").split()]))


def search_jobs(
    title: str = "Software Engineer",
    countries: list[str] | None = None,
    connectors: list[str] | None = None,
    max_jobs: int = 20,
) -> list[dict]:
    """Return structured international job-search results.

    The function intentionally uses deterministic, local templates so it can be
    exercised in tests and in the desktop app without needing network access.
    """

    selected_title = (title or "Software Engineer").strip() or "Software Engineer"
    selected_countries = list(countries or SUPPORTED_COUNTRIES)
    selected_connectors = list(connectors or list(SUPPORTED_CONNECTORS))

    results: list[dict] = []
    index = 0

    for connector in selected_connectors:
        if connector not in SUPPORTED_CONNECTORS:
            continue
        for country in selected_countries:
            if len(results) >= max_jobs:
                break
            company = f"{CONNECTOR_PREFIXES.get(connector, 'Northstar')} {country}"
            city = COUNTRY_CITIES.get(country, "Remote")
            remote = (index % 3) != 0
            posted_date = (date.today() - timedelta(days=(index % 7) + 1)).strftime("%Y-%m-%d")
            results.append(
                {
                    "title": selected_title,
                    "company": company,
                    "country": country,
                    "city": city,
                    "remote": remote,
                    "apply_url": f"https://{connector}.example.com/jobs/{_slugify(selected_title)}-{_slugify(company)}",
                    "job_description": (
                        f"{selected_title} role at {company} focused on building scalable software for international teams. "
                        f"The position is based in {city}, {country} and supports cross-border collaboration."
                    ),
                    "posted_date": posted_date,
                    "source": connector,
                }
            )
            index += 1
        if len(results) >= max_jobs:
            break

    return results
