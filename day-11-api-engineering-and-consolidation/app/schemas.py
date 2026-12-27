"""Request and response shapes. FastAPI validates against these."""

from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    top_k: int = Field(default=4, ge=1, le=20)


class Source(BaseModel):
    chunk_id: str
    text: str


class QueryResponse(BaseModel):
    answer: str
    sources: list[Source]
    timings: dict[str, float]  # seconds per step
    model: str
