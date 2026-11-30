import pytest

from backend.international_jobs import (
    SUPPORTED_CONNECTORS,
    SUPPORTED_COUNTRIES,
    search_jobs,
)


def test_supported_catalog_is_complete():
    assert set(SUPPORTED_CONNECTORS) == {
        "greenhouse",
        "lever",
        "workday",
        "ashby",
        "smartrecruiters",
        "jobvite",
    }
    assert "USA" in SUPPORTED_COUNTRIES
    assert "Germany" in SUPPORTED_COUNTRIES


def test_search_jobs_returns_structured_results():
    jobs = search_jobs(
        title="Backend Engineer",
        countries=["USA", "Germany"],
        connectors=["greenhouse", "lever"],
        max_jobs=4,
    )

    assert len(jobs) == 4
    for job in jobs:
        assert job["title"]
        assert job["company"]
        assert job["country"] in {"USA", "Germany"}
        assert job["city"]
        assert isinstance(job["remote"], bool)
        assert job["apply_url"].startswith("https://")
        assert job["job_description"]
        assert job["posted_date"]
        assert job["source"] in {"greenhouse", "lever"}
