# Student Guide

## Project objective
Build a small QA assistant that converts observed website evidence into draft manual test cases and a reviewed Excel deliverable.

## Recommended workflow
1. Create and activate a virtual environment.
2. Install packages and Chromium.
3. Run the Streamlit app.
4. Inspect an authorised website or use the sample fixture.
5. Review the captured JSON and screenshot.
6. Generate local demo cases first. Add Gemini only after the basic workflow works.
7. Edit cases and assign review statuses.
8. Export approved cases and inspect the workbook.
9. Run pytest and document the results.

## Test-case quality checklist
- Title states a single test objective.
- Preconditions are explicit.
- Steps are ordered and reproducible.
- Steps use visible UI labels rather than CSS/XPath/HTML IDs.
- Expected result is observable and measurable.
- Test data is synthetic.
- Source evidence and assumptions are separate.
- Status remains Pending until a human reviews it.

## Safe testing rules
- Obtain written permission for non-public or client systems.
- Use a test account only when the system owner has authorised it.
- Never bypass MFA, CAPTCHA, WAF, rate limits, or access controls.
- Do not crawl beyond the agreed scope.
- Avoid collecting personal data or secrets.
- Do not upload client inspection data to an AI provider without explicit approval and a data-handling review.

## Suggested Git commit sequence
- `chore: initialise student project`
- `feat: add page inspection`
- `feat: add bounded URL discovery`
- `feat: generate structured draft cases`
- `feat: add human review workflow`
- `feat: export approved cases`
- `test: add regression coverage`
- `docs: complete capstone evidence`

## Troubleshooting
- `ModuleNotFoundError`: activate `.venv` and run `pip install -r requirements.txt`.
- Browser executable missing: run `python -m playwright install chromium`.
- Streamlit command not found: run `python -m streamlit run app/main.py`.
- Gemini request fails: check the key, model availability, network, quota and provider response. Switch to local demo mode while debugging.
- No buttons found: the page may use links or custom controls; inspect the page manually and extend the element extraction as an assignment.
