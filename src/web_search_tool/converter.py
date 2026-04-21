"""HTML to markdown converter for cleaning fetched web content."""

from markdownify import markdownify


def html_to_markdown(html: str) -> str:
    """Convert HTML to markdown, stripping scripts, styles, and nav elements."""
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    return markdownify(str(soup), heading_style="ATX", strip=["a"]).strip()
