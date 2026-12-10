import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

DATA_DIR = ROOT_DIR / "data"
INSPECTION_DIR = DATA_DIR / "inspection_results"
SCREENSHOT_DIR = DATA_DIR / "screenshots"
EXPORT_DIR = DATA_DIR / "exports"

for folder in (INSPECTION_DIR, SCREENSHOT_DIR, EXPORT_DIR):
    folder.mkdir(parents=True, exist_ok=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash").strip()
MAX_DISCOVERED_PAGES = max(1, min(int(os.getenv("MAX_DISCOVERED_PAGES", "5")), 20))
PAGE_TIMEOUT_MS = max(5000, min(int(os.getenv("PAGE_TIMEOUT_MS", "20000")), 60000))
