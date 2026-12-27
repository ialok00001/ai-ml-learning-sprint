"""Connects the API to the RAG pipeline. No FastAPI code here."""

from app.schemas import QueryRequest, QueryResponse


class ModelUnavailableError(RuntimeError):
    """Raise when Ollama cannot be reached or the model is missing."""


def answer_query(request: QueryRequest) -> QueryResponse:
    """Run the Day 6 pipeline and convert its result to a QueryResponse."""
    raise NotImplementedError("answer_query")
