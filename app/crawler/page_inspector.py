from pathlib import Path
from urllib.parse import urlparse
import json
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError


def validate_http_url(url: str) -> str:
    parsed = urlparse(url.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("Enter a complete http:// or https:// URL.")
    if parsed.username or parsed.password:
        raise ValueError("Do not embed usernames or passwords in URLs.")
    return url.strip()


def inspect_page(
    url: str,
    output_dir: str = "data/inspection_results",
    screenshot_dir: str = "data/screenshots",
    timeout_ms: int = 20000,
) -> dict:
    """Inspect common page elements and save inspection JSON and screenshot."""
    url = validate_http_url(url)
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    Path(screenshot_dir).mkdir(parents=True, exist_ok=True)
    result = {"requested_url": url, "success": False, "error": None}

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            response = page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)

            buttons = page.locator(
                "button, input[type=button], input[type=submit], input[type=reset]"
            ).evaluate_all(
                """els => els.slice(0, 100).map((e, i) => {
                    const labels = e.labels
                        ? Array.from(e.labels).map(x => x.innerText.trim()).filter(Boolean)
                        : [];
                    const name = e.getAttribute('aria-label')
                        || e.getAttribute('title')
                        || labels.join(' ')
                        || (e.innerText || '').trim()
                        || e.value
                        || '';
                    return {
                        index: i + 1,
                        tag: e.tagName.toLowerCase(),
                        type: e.getAttribute('type') || '',
                        name: name.trim(),
                        text: (e.innerText || '').trim(),
                        value: e.value || '',
                        disabled: !!e.disabled
                    };
                })"""
            )

            inputs = page.locator(
                "input:not([type=hidden]), textarea, select"
            ).evaluate_all(
                """els => els.slice(0, 150).map((e, i) => {
                    const labels = e.labels
                        ? Array.from(e.labels).map(x => x.innerText.trim()).filter(Boolean)
                        : [];
                    const ariaLabel = e.getAttribute('aria-label') || '';
                    const labelledBy = e.getAttribute('aria-labelledby') || '';
                    const name = labels.join(' ')
                        || ariaLabel
                        || labelledBy
                        || e.getAttribute('placeholder')
                        || e.getAttribute('name')
                        || '';
                    const isSelect = e.tagName.toLowerCase() === 'select';
                    return {
                        index: i + 1,
                        tag: e.tagName.toLowerCase(),
                        type: e.getAttribute('type') || (isSelect ? 'select' : ''),
                        name: name.trim(),
                        placeholder: e.getAttribute('placeholder') || '',
                        required: !!e.required,
                        disabled: !!e.disabled,
                        option_count: isSelect ? e.options.length : 0
                    };
                })"""
            )

            links = page.locator("a[href]").evaluate_all(
                """els => els.slice(0, 200).map(a => ({
                    text: (a.innerText || a.getAttribute('aria-label') || '').trim(),
                    href: a.href
                }))"""
            )

            result.update({
                "url": page.url,
                "title": page.title(),
                "status": response.status if response else None,
                "headings": page.locator("h1, h2, h3").all_text_contents()[:50],
                "buttons": buttons,
                "inputs": inputs,
                "links": links,
                "forms_count": page.locator("form").count(),
                "tables_count": page.locator("table").count(),
                "success": True,
            })

            screenshot_path = Path(screenshot_dir) / "inspection.png"
            page.screenshot(path=str(screenshot_path), full_page=True)
            result["screenshot"] = str(screenshot_path)

        except PlaywrightTimeoutError:
            result["error"] = f"Navigation timed out after {timeout_ms} ms."
        except Exception as exc:
            result["error"] = f"{type(exc).__name__}: {exc}"
        finally:
            browser.close()

    output_path = Path(output_dir) / "inspection.json"
    output_path.write_text(
        json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    result["output_file"] = str(output_path)
    return result
