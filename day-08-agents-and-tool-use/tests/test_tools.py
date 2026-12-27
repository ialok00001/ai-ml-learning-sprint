import pytest

pytest.importorskip("pydantic", reason="Day 8 needs: pip install pydantic")

from pydantic import ValidationError

from src import tools
from src.schemas import SearchInput


def test_search_input_rejects_bad_values():
    with pytest.raises(ValidationError):
        SearchInput(query="")
    with pytest.raises(ValidationError):
        SearchInput(query="attention", top_k=1000)


def test_unknown_tool_is_refused():
    result = tools.run_tool("delete_everything", {})
    assert not result.ok
    assert result.error


def test_invalid_arguments_become_an_error_result():
    result = tools.run_tool("search_corpus", {"query": ""})
    assert not result.ok
    assert result.error


def test_tool_crash_becomes_an_error_result(monkeypatch):
    def broken(**kwargs):
        raise RuntimeError("index unavailable")

    monkeypatch.setitem(tools.TOOLS, "search_corpus", broken)
    result = tools.run_tool("search_corpus", {"query": "attention"})
    assert not result.ok
    assert result.error


# TODO: test that run_agent stops at max_steps (monkeypatch call_model).
# TODO: test that check_citations catches an invented source.
