import pytest

from src.metrics import precision_at_k, recall_at_k, reciprocal_rank

RETRIEVED = ["d3", "d1", "d7", "d2"]
RELEVANT = {"d1", "d2", "d9"}


def test_precision_at_k():
    assert precision_at_k(RETRIEVED, RELEVANT, k=2) == pytest.approx(1 / 2)
    assert precision_at_k(RETRIEVED, RELEVANT, k=4) == pytest.approx(2 / 4)


def test_recall_at_k():
    assert recall_at_k(RETRIEVED, RELEVANT, k=2) == pytest.approx(1 / 3)
    assert recall_at_k(RETRIEVED, RELEVANT, k=4) == pytest.approx(2 / 3)


def test_reciprocal_rank():
    assert reciprocal_rank(RETRIEVED, RELEVANT) == pytest.approx(1 / 2)
    assert reciprocal_rank(RETRIEVED, {"missing"}) == 0.0
