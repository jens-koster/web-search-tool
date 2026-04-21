"""Tests for HTML to markdown converter."""

from web_search_tool.converter import html_to_markdown


def test_strips_script_and_style() -> None:
    """Scripts and styles should be removed."""
    html = "<html><body><script>alert(1)</script><p>Hello</p></body></html>"
    result = html_to_markdown(html)
    assert "alert" not in result
    assert "Hello" in result


def test_preserves_headings() -> None:
    """H1/H2 headings should be converted to markdown ATX style."""
    html = "<html><body><h1>Title</h1><p>Body</p></body></html>"
    result = html_to_markdown(html)
    assert "# Title" in result


def test_strips_nav_footer() -> None:
    """Nav and footer elements should be removed."""
    html = "<html><body><nav>Menu</nav><p>Content</p><footer>Footer</footer></body></html>"
    result = html_to_markdown(html)
    assert "Menu" not in result
    assert "Footer" not in result
    assert "Content" in result
