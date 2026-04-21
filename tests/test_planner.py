"""Tests for the query planner."""

from unittest.mock import MagicMock, patch

from web_search_tool.planner import plan_search


@patch("web_search_tool.planner.Client")
def test_plan_search_returns_list(mock_client_cls: MagicMock) -> None:
    """plan_search should return a list of strings from LLM JSON output."""
    mock_client = MagicMock()
    mock_client_cls.return_value = mock_client
    mock_client.chat.return_value.message.content = '["python type hints", "PEP 484"]'

    result = plan_search("what are python type hints")

    assert isinstance(result, list)
    assert result == ["python type hints", "PEP 484"]
