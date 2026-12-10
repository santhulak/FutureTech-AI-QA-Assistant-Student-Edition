from urllib.parse import urljoin, urlparse, urldefrag
from collections import deque
from playwright.sync_api import sync_playwright
from .page_inspector import validate_http_url

def discover_same_domain_urls(start_url: str, max_pages: int = 5, timeout_ms: int = 15000) -> list[str]:
    """Discover a small number of same-host links; no login/access-control bypass."""
    start_url = validate_http_url(start_url)
    host = urlparse(start_url).netloc.lower()
    max_pages = max(1, min(int(max_pages), 20))
    found, seen = [], {start_url}
    queue = deque([start_url])
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        while queue and len(found) < max_pages:
            current = queue.popleft()
            try:
                page.goto(current, wait_until="domcontentloaded", timeout=timeout_ms)
                found.append(current)
                hrefs = page.locator("a[href]").evaluate_all(
                    "(els) => els.map(a => a.href).slice(0, 300)"
                )
                for href in hrefs:
                    absolute, _ = urldefrag(urljoin(current, href))
                    parsed = urlparse(absolute)
                    if parsed.scheme in {"http", "https"} and parsed.netloc.lower() == host:
                        if absolute not in seen:
                            seen.add(absolute)
                            queue.append(absolute)
                    if len(found) + len(queue) >= max_pages * 3:
                        break
            except Exception:
                # A failed page is skipped; the calling app reports discovered pages only.
                continue
        browser.close()
    return found[:max_pages]
