import pytest

pytest.importorskip("fastapi", reason="Day 11 needs: pip install fastapi uvicorn httpx")
pytest.importorskip("httpx", reason="Day 11 needs: pip install fastapi uvicorn httpx")

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").status_code == 200


def test_empty_question_is_rejected():
    assert client.post("/query", json={"question": ""}).status_code == 422


def test_query_returns_answer_and_sources():
    response = client.post("/query", json={"question": "What is attention?"})
    assert response.status_code == 200
    assert {"answer", "sources", "timings"} <= response.json().keys()


# TODO: replace the real pipeline with a fake one, so tests run without Ollama.
# TODO: test that ModelUnavailableError produces a 503.
