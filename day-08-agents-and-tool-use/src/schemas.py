"""Data passed between the model, the tools and the user."""

from pydantic import BaseModel, Field


class SearchInput(BaseModel):
    """Arguments the model may pass to search_corpus."""

    query: str = Field(min_length=1, max_length=500)
    top_k: int = Field(default=5, ge=1, le=20)


# TODO: add input schemas for the passage and summary tools.


class ToolResult(BaseModel):
    """Every tool returns this, for success and for failure."""

    ok: bool
    content: str = ""
    error: str | None = None


class Report(BaseModel):
    """Final structured output."""

    question: str
    summary: str
    sources: list[str]
    # TODO: which other fields would let a reader check the answer?
