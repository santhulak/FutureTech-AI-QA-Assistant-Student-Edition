# FutureTech AI QA Assistant — GitHub Student Edition

A six-week educational capstone for learning Python, Playwright, Streamlit, AI-assisted test design, human review, Excel reporting, and basic automated testing.

> **Educational starter project:** This repository is a learning scaffold, not a production-ready security scanner or a replacement for the private FutureTech QA Assistant. Inspect only websites you own or are explicitly authorised to test. Do not bypass authentication, MFA, CAPTCHA, rate limits, or access controls.

## What students will build

1. Inspect a permitted website page with Playwright.
2. Capture page metadata and a basic inventory of visible controls.
3. Generate draft manual test cases from inspection data.
4. Review and approve/reject cases with a human-in-the-loop workflow.
5. Export approved cases to a client-facing Excel workbook.
6. Run automated tests and present a capstone demonstration.

## Learning outcomes

- Set up a Python project and virtual environment.
- Use Playwright Python for browser-based inspection.
- Work with JSON and structured test-case data.
- Understand prompts and optional LLM integration.
- Build a small Streamlit interface.
- Apply review statuses and approval gates.
- Export Excel reports with OpenPyXL.
- Write regression tests with pytest and use GitHub Actions.

## Requirements

- Python 3.10 or newer (Python 3.11 recommended).
- Git and a GitHub account.
- VS Code or another Python IDE.
- Internet access for installing packages and opening permitted demo sites.
- Optional Gemini API key for AI-assisted generation. The app works in local demo mode without an API key.

## Quick start — Windows PowerShell

```powershell
git clone https://github.com/YOUR-USERNAME/FutureTech-AI-QA-Assistant-Student-Edition.git
cd FutureTech-AI-QA-Assistant-Student-Edition

py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium

Copy-Item .env.example .env
python -m streamlit run app/main.py
```

If PowerShell blocks activation, use:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Quick start — macOS/Linux

```bash
git clone https://github.com/YOUR-USERNAME/FutureTech-AI-QA-Assistant-Student-Edition.git
cd FutureTech-AI-QA-Assistant-Student-Edition

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium

cp .env.example .env
python -m streamlit run app/main.py
```

## Run tests

```bash
python -m pytest -v
```

The tests use synthetic data and do not need a browser or API key.

## AI configuration (optional)

1. Create a Gemini API key using the provider's official console.
2. Put it only in your local `.env` file:
   ```dotenv
   GEMINI_API_KEY=your_key_here
   GEMINI_MODEL=gemini-2.0-flash
   ```
3. Restart Streamlit and select **Gemini** in the app.

Never commit `.env`, API keys, passwords, cookies, tokens, or client data. The default mode is local demo generation and requires no key. Confirm the current model name and provider terms before use; model availability can change.

## Repository map

```text
app/
  main.py                  Streamlit learning interface
  config.py                Local configuration
  crawler/
    page_inspector.py      Playwright page inspection
    url_discovery.py       Bounded same-domain link discovery
  ai_engine/
    generator.py           Local demo + optional Gemini generation
    review.py              Review status helpers
    excel_exporter.py      Approved-only Excel export
data/
  inspection_results/      Generated inspection JSON (ignored by Git)
  exports/                 Generated workbooks (ignored by Git)
assignments/week_01..06/    Student tasks and evidence checklists
docs/                      Architecture, setup and course guide
sample_data/               Safe synthetic inspection fixture
solutions/                 Instructor-only guidance placeholder
tests/                     Automated tests
.github/workflows/         GitHub Actions workflow
```

## Six-week learning plan

| Week | Focus | Submission |
|---|---|---|
| 1 | Python setup, project structure, QA foundations | Environment evidence and 10 manual test cases |
| 2 | Playwright inspection and bounded page discovery | Inspection JSON, screenshot, element inventory |
| 3 | Structured AI-assisted test generation | Cases for two pages and prompt worksheet |
| 4 | Human review, persistence and traceability | Reviewed case set and status evidence |
| 5 | Excel reporting and pytest | Client/internal workbook and passing tests |
| 6 | Capstone, security review and presentation | README, source, sample outputs and 5–8 minute demo |

## Student workflow

1. Read `docs/STUDENT_GUIDE.md`.
2. Complete one weekly assignment at a time.
3. Commit your work in small, meaningful Git commits.
4. Do not submit secrets or real client information.
5. Use synthetic/demo data in screenshots and sample exports.
6. Complete `docs/CAPSTONE_RUBRIC.md` self-assessment before final submission.

## Important limitations

- The crawler is intentionally bounded and does not attempt to bypass login or access restrictions.
- Dynamic pages, inaccessible controls, shadow DOM, iframes, and complex web applications may need manual inspection or additional code.
- AI-generated cases can be inaccurate, incomplete, duplicated, or based on assumptions. Human review is mandatory.
- The optional Gemini integration sends inspection text to the configured AI provider. Do not send confidential client data or personal information unless you have explicit authorisation and have reviewed the provider's data-handling terms.
- This starter does not include the private FutureTech production application or any customer-specific code/data.

## License

See `LICENSE`. The educational starter is provided for learning and portfolio use. Third-party packages remain under their respective licenses.
