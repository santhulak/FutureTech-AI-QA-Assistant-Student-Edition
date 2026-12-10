# Architecture

```text
Student
  |
  v
Streamlit UI (app/main.py)
  |
  +--> Playwright inspector --> inspection JSON + screenshot
  |
  +--> Bounded URL discovery --> same-host URL list
  |
  +--> Test-case generator
  |       +--> Local deterministic demo mode
  |       +--> Optional Gemini API adapter
  |
  +--> Human review and status gate
  |
  +--> Approved-only Excel exporter
```

## Main modules
- `crawler/page_inspector.py`: validates HTTP(S) URL format, opens a page, captures metadata and selected visible elements.
- `crawler/url_discovery.py`: discovers a bounded number of same-host links.
- `ai_engine/generator.py`: produces deterministic demo cases or requests AI-generated JSON.
- `ai_engine/review.py`: validates statuses and filters approved cases.
- `ai_engine/excel_exporter.py`: creates an approved-only workbook.
- `main.py`: Streamlit tabs that connect the learning workflow.

## Deliberate educational simplifications
This version uses session state for review data and a single-page inspection output file. It does not provide multi-user authentication, durable project database, role-based access, secure client tenancy, audit logging, or production-grade crawl controls. These are extension topics, not claims about this starter.
