import pytest
from app.ai_engine.review import set_review_status, approved_cases

def test_approved_cases_filters_only_approved():
    cases = [
        {"test_case_id": "TC-001", "review_status": "Approved"},
        {"test_case_id": "TC-002", "review_status": "Needs Review"},
        {"test_case_id": "TC-003", "review_status": "Rejected"},
    ]
    assert [c["test_case_id"] for c in approved_cases(cases)] == ["TC-001"]

def test_set_review_status_updates_copy():
    original = {"test_case_id": "TC-001", "review_status": "Pending"}
    updated = set_review_status(original, "Approved")
    assert updated["review_status"] == "Approved"
    assert original["review_status"] == "Pending"

def test_invalid_review_status_raises():
    with pytest.raises(ValueError):
        set_review_status({"test_case_id": "TC-001"}, "Done")
