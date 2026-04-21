"""Search engine integration: converts search terms to URLs via DuckDuckGo."""

from duckduckgo_search import DDGS


def search_to_urls(terms: list[str], max_results_per_term: int = 3) -> list[str]:
    """Return a deduplicated list of URLs for the given search terms."""
    urls = []
    seen = set()
    with DDGS() as ddgs:
        for term in terms:
            for result in ddgs.text(term, max_results=max_results_per_term):
                url = result["href"]
                if url not in seen:
                    seen.add(url)
                    urls.append(url)
    return urls
