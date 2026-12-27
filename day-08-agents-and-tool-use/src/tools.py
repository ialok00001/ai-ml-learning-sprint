"""The only actions the agent may take. No shell and no free file access."""

from src.schemas import ToolResult


def search_corpus(query, top_k=5):
    """Search the local corpus and return a ToolResult listing passage ids."""
    raise NotImplementedError("search_corpus")


def get_passage(passage_id):
    """Return one passage as a ToolResult."""
    raise NotImplementedError("get_passage")


def summarise_evidence(passage_ids):
    """Summarise passages, keeping track of their ids."""
    raise NotImplementedError("summarise_evidence")


# Tool name -> function. Anything not listed here must be refused.
TOOLS = {
    "search_corpus": search_corpus,
    "get_passage": get_passage,
    "summarise_evidence": summarise_evidence,
}


def run_tool(name, arguments) -> ToolResult:
    """Validate the call, run the tool, and never raise.

    An unknown tool, bad arguments or a crash inside a tool all become
    ToolResult(ok=False, error=...), so the model can see what went wrong.
    Look the tool up in TOOLS at call time.
    """
    raise NotImplementedError("run_tool")
