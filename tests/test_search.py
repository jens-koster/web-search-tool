"""Tests for search engine integration."""

from unittest.mock import MagicMock, patch

from web_search_tool.search import search_to_urls


@patch("web_search_tool.search.DDGS")
def test_search_to_urls_deduplicates(mock_ddgs_cls: MagicMock) -> None:
    """search_to_urls should return deduplicated URLs across terms."""
    mock_ddgs = MagicMock()
    mock_ddgs_cls.return_value.__enter__.return_value = mock_ddgs
    mock_ddgs.text.side_effect = [
        [{"href": "https://example.com/a"}, {"href": "https://example.com/b"}],
        [{"href": "https://example.com/b"}, {"href": "https://example.com/c"}],
    ]

    result = search_to_urls(["term one", "term two"])

    assert result == ["https://example.com/a", "https://example.com/b", "https://example.com/c"]
