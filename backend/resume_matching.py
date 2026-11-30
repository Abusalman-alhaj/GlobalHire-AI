"""Simple resume-match scoring helpers for LangHire jobs."""

from __future__ import annotations


def analyze_resume_match(job: dict, profile: dict) -> dict:
    """Return a lightweight match score for a job against a candidate profile."""
    title = str(job.get("title", "") or "").lower()
    description = str(job.get("description") or job.get("job_description") or "").lower()
    location = str(job.get("location", "") or "").lower()

    profile_skills = [str(skill).lower() for skill in (profile.get("skills") or []) if str(skill).strip()]
    profile_titles = [str(title).lower() for title in (profile.get("target_job_titles") or []) if str(title).strip()]

    matched_skills = [skill for skill in profile_skills if skill in title or skill in description]
    title_overlap = any(term in title for term in profile_titles) or any(term in description for term in profile_titles)

    score = 0.25
    if matched_skills:
        score += min(0.45, 0.15 * len(matched_skills))
    if title_overlap:
        score += 0.2
    if any(keyword in description for keyword in ["azure", "fastapi", "python", "backend", "api"]):
        score += 0.1

    score = min(1.0, round(score, 2))
    if score >= 0.8:
        label = "strong"
    elif score >= 0.55:
        label = "good"
    else:
        label = "weak"

    return {
        "resume_match_score": score,
        "resume_match_label": label,
        "resume_match_highlight": score >= 0.7,
        "matched_skills": matched_skills,
        "matched_title": bool(title_overlap),
        "location_hint": bool(location),
    }
