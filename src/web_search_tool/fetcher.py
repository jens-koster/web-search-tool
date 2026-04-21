"""Web fetcher: retrieves raw text content from URLs."""

import httpx


def fetch_url(url: str, timeout: int = 10) -> str:
    """Fetch plain text content from a URL."""
    headers = {"User-Agent": "Mozilla/5.0 (compatible; web-search-tool/0.1)"}
    response = httpx.get(url, headers=headers, timeout=timeout, follow_redirects=True)
    response.raise_for_status()
    return response.text


def fetch_urls(urls: list[str]) -> dict[str, str]:
    """Fetch multiple URLs, returning a mapping of URL to content."""
    results = {}
    for url in urls:
        try:
            results[url] = fetch_url(url)
        except Exception as e:
            results[url] = f"ERROR: {e}"
    return results
