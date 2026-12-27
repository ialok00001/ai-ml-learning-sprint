"""FastAPI application.

    cd day-11-api-engineering-and-consolidation
    uvicorn app.main:app --reload

Interactive docs: http://127.0.0.1:8000/docs
"""

import logging

from fastapi import FastAPI

from app import services
from app.schemas import QueryRequest, QueryResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("sprint-api")

app = FastAPI(title="Local Research Assistant")


@app.get("/health")
def health():
    # TODO: also report whether the model can be reached
    return {"status": "ok"}


@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    # TODO: turn services.ModelUnavailableError into a 503 with a useful message
    # TODO: log the latency and the outcome of each request
    return services.answer_query(request)
