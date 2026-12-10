from app.ai_engine.generator import generate_local_demo_cases


def test_generator_uses_real_button_names_and_ignores_empty_labels():
    inspection = {
        "url": "https://example.test/form",
        "title": "Web form",
        "buttons": [
            {"name": "", "tag": "button"},
            {"name": "Submit", "tag": "button", "type": "submit"},
        ],
        "inputs": [],
    }
    cases = generate_local_demo_cases(inspection)
    assert len(cases) == 1
    assert "Submit" in cases[0]["title"]
    assert "Button 1" not in cases[0]["title"]


def test_generator_creates_cases_for_form_fields():
    inspection = {
        "url": "https://example.test/form",
        "title": "Contact",
        "buttons": [],
        "inputs": [
            {"name": "Email address", "tag": "input", "type": "email"},
            {"name": "Subscribe", "tag": "input", "type": "checkbox"},
            {"name": "Country", "tag": "select", "type": "select", "option_count": 4},
        ],
    }
    cases = generate_local_demo_cases(inspection)
    titles = [case["title"] for case in cases]
    assert any("Email address" in title for title in titles)
    assert any("Subscribe" in title for title in titles)
    assert any("Country" in title for title in titles)
    assert all(case["review_status"] == "Pending" for case in cases)
