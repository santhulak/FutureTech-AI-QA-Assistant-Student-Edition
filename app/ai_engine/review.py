VALID_STATUSES = {"Pending", "Needs Review", "Approved", "Rejected"}

def set_review_status(case: dict, status: str) -> dict:
    if status not in VALID_STATUSES:
        raise ValueError(f"Status must be one of: {', '.join(sorted(VALID_STATUSES))}")
    updated = dict(case)
    updated["review_status"] = status
    return updated

def approved_cases(cases: list[dict]) -> list[dict]:
    return [case for case in cases if case.get("review_status") == "Approved"]
