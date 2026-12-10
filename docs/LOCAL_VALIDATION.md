# Local validation note

The repository includes pytest tests for review status handling, local demo generation, and approved-only Excel export.

Run locally:
```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

Playwright browser installation is required only for live inspection demonstrations:
```bash
python -m playwright install chromium
```
