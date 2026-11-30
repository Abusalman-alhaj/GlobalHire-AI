from backend.resume_matching import analyze_resume_match


def test_analyze_resume_match_returns_structured_fields():
    result = analyze_resume_match(
        {
            "title": "Senior Python Engineer",
            "company": "Northstar Labs",
            "description": "We need a Python engineer with FastAPI and Azure experience.",
        },
        {
            "skills": ["Python", "FastAPI", "Azure"],
            "target_job_titles": ["Python Engineer", "Backend Engineer"],
            "work_authorization": "Authorized to work in the US",
            "visa_sponsorship_needed": False,
        },
    )

    assert result["resume_match_score"] >= 0.7
    assert result["resume_match_label"] == "strong"
    assert result["resume_match_highlight"] is True
    assert "python" in result["matched_skills"]
