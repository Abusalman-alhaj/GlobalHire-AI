import pytest

from backend.visa_sponsorship import analyze_visa_sponsorship


def test_analyze_visa_sponsorship_returns_structured_fields():
    result = analyze_visa_sponsorship(
        {
            "title": "Software Engineer",
            "company": "Northstar Germany",
            "country": "Germany",
            "city": "Berlin",
            "remote": True,
            "job_description": "We are hiring a Software Engineer and support relocation.",
            "source": "greenhouse",
        }
    )

    assert result["visa_sponsorship_available"] is True
    assert result["relocation_support"] is True
    assert result["visa_type"] == "work permit"
    assert 0 <= result["confidence_score"] <= 1
    assert result["highlight"] is True
