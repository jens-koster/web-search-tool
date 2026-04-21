"""Pipeline: orchestrates planner, search, fetcher, and extractor."""

from web_search_tool.converter import html_to_markdown
from web_search_tool.extractor import extract_context
from web_search_tool.fetcher import fetch_urls
from web_search_tool.planner import plan_search
from web_search_tool.search import search_to_urls


def run(query: str, model: str = "llama3.1", ollama_host: str = "http://localhost:11434") -> str:
    """Run the full search pipeline and return focused context for the query."""
    search_terms = plan_search(query, model=model, host=ollama_host)
    urls = search_to_urls(search_terms)
    raw_pages = fetch_urls(urls)
    contexts = []
    for url, content in raw_pages.items():
        if not content.startswith("ERROR:"):
            markdown = html_to_markdown(content)
            ctx = extract_context(query, markdown, model=model, host=ollama_host)
            contexts.append(f"[{url}]\n{ctx}")
    return "\n\n".join(contexts)
