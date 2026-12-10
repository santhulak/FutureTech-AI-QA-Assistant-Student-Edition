import json
import re
import requests


def _clean(value: str) -> str:
    return " ".join(str(value or "").split()).strip()


def _unique_labels(items: list[dict]) -> list[dict]:
    """Keep named controls only and avoid duplicate names."""
    result, seen = [], set()
    for item in items or []:
        name = _clean(item.get("name") or item.get("text") or item.get("value"))
        if not name:
            continue
        key = (item.get("tag", ""), item.get("type", ""), name.casefold())
        if key in seen:
            continue
        seen.add(key)
        copied = dict(item)
        copied["name"] = name
        result.append(copied)
    return result


def generate_local_demo_cases(inspection: dict) -> list[dict]:
    """
    Deterministic educational generator based only on observed controls.
    It creates draft presence/availability checks, not unverified business rules.
    """
    page_url = inspection.get("url") or inspection.get("requested_url") or "Unknown page"
    page_title = _clean(inspection.get("title")) or "the page"
    cases = []
    counter = 1

    def add_case(title, steps, expected, evidence, test_type=("UI", "Smoke")):
        nonlocal counter
        cases.append({
            "test_case_id": f"TC-{counter:03d}",
            "title": title,
            "source_page": page_url,
            "preconditions": ["The authorised page is reachable."],
            "test_data": {},
            "steps": steps,
            "expected_result": expected,
            "test_type": list(test_type),
            "priority": "Medium",
            "source_evidence": evidence,
            "assumptions": [],
            "review_status": "Pending",
        })
        counter += 1

    named_buttons = _unique_labels(inspection.get("buttons", []))
    for button in named_buttons[:8]:
        name = button["name"]
        add_case(
            f"Verify the '{name}' control is displayed on {page_title}",
            [f"Navigate to {page_url}", f"Locate the '{name}' control"],
            f"The '{name}' control is displayed and is not disabled.",
            [f"Observed control label: {name}", f"Control type: {button.get('type') or button.get('tag', 'button')}"],
        )

    named_inputs = _unique_labels(inspection.get("inputs", []))
    for field in named_inputs[:12]:
        name = field["name"]
        field_type = (field.get("type") or field.get("tag") or "input").lower()
        if field_type in {"checkbox", "radio"}:
            expected = f"The '{name}' control is displayed and can be identified by its label."
            test_type = ("UI", "Accessibility")
        elif field_type == "select":
            expected = f"The '{name}' dropdown is displayed and exposes its available options."
            test_type = ("UI", "Functional")
        else:
            expected = f"The '{name}' field is displayed and can be identified by its label or prompt."
            test_type = ("UI", "Usability")
        add_case(
            f"Verify the '{name}' form control is available",
            [f"Navigate to {page_url}", f"Locate the '{name}' {field_type} control"],
            expected,
            [f"Observed form control: {name}", f"Observed type: {field_type}"],
            test_type,
        )

    if not cases:
        add_case(
            f"Verify that {page_title} loads",
            [f"Navigate to {page_url}", "Wait for the page content to load"],
            "The page title and primary content are displayed.",
            ["Page title and navigation status captured by the inspector"],
            ("Functional", "Smoke"),
        )

    return cases


def generate_gemini_cases(inspection: dict, api_key: str, model: str) -> list[dict]:
    """Optional Gemini REST call. Send only data you are authorised to share."""
    if not api_key:
        raise ValueError("GEMINI_API_KEY is empty.")
    prompt = f"""
You are a QA test designer. Use only the observed page evidence below.
Return JSON only: an array of test cases with keys:
test_case_id,title,source_page,preconditions,test_data,steps,expected_result,
test_type,priority,source_evidence,assumptions,review_status.
Rules:
- Use visible, accessible labels in manual steps.
- Ignore unnamed controls; do not call them Button 1 or Input 1.
- Never invent controls, options, validation rules, or successful business outcomes.
- Expected results must be limited to what the inspection evidence supports.
- Mark every case Pending for human review.
Inspection evidence:
{json.dumps(inspection, ensure_ascii=False)[:14000]}
"""
    endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    response = requests.post(
        endpoint,
        params={"key": api_key},
        json={
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"},
        },
        timeout=60,
    )
    response.raise_for_status()
    payload = response.json()
    text = payload["candidates"][0]["content"]["parts"][0]["text"]
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip(), flags=re.I)
    cases = json.loads(text)
    if not isinstance(cases, list):
        raise ValueError("AI response must be a JSON array.")
    for i, case in enumerate(cases, 1):
        case.setdefault("test_case_id", f"TC-{i:03d}")
        case.setdefault("review_status", "Pending")
        case.setdefault("source_page", inspection.get("url", ""))
    return cases
