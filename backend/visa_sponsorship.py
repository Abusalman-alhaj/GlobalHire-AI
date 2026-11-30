"""Simple visa sponsorship detection helpers for LangHire jobs."""

from __future__ import annotations


def analyze_visa_sponsorship(job: dict) -> dict:
    """Return structured sponsorship analysis for a job record.

    The implementation intentionally stays deterministic and lightweight so it
    can be used locally without external services.
    """

    description = str(
        job.get("job_description")
        or job.get("description")
        or job.get("description_text")
        or job.get("details")
        or ""
    )
    text = " ".join(
        [
            str(job.get("title", "")),
            str(job.get("company", "")),
            str(job.get("country", "")),
            str(job.get("city", "")),
            description,
            str(job.get("source", "")),
            str(job.get("location", "")),
        ]
    ).lower()
    relocation_terms = ["relocation", "visa", "sponsor", "work permit", "immigration", "sponsorship"]
    sponsorship_available = any(term in text for term in relocation_terms)

    country = (job.get("country") or "").strip()
    relocation_support = any(term in text for term in ["relocation", "move", "relocate", "immigrate"])
    visa_type = "work permit"
    if country in {"United Kingdom", "UK"}:
        visa_type = "skilled worker visa"
    elif country in {"Germany"}:
        visa_type = "work permit"
    elif country in {"Canada"}:
        visa_type = "work permit"
    elif country in {"USA", "United States", "US"}:
        visa_type = "H-1B"

    confidence = 0.65
    if sponsorship_available and relocation_support:
        confidence = 0.88
    elif sponsorship_available:
        confidence = 0.72

    return {
        "visa_sponsorship_available": sponsorship_available,
        "relocation_support": relocation_support,
        "visa_type": visa_type,
        "confidence_score": round(confidence, 2),
        "highlight": sponsorship_available and relocation_support,
    }
