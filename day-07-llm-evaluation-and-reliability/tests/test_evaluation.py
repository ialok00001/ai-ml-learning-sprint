import pytest

from src.evaluation import cohens_kappa, token_f1


def test_token_f1():
    assert token_f1("the cat sat", "The cat sat") == pytest.approx(1.0)
    assert token_f1("dog", "cat") == 0.0
    # precision 1/2, recall 1/1
    assert token_f1("a cat", "cat") == pytest.approx(2 / 3)


def test_cohens_kappa():
    assert cohens_kappa([0, 1, 0, 1], [0, 1, 0, 1]) == pytest.approx(1.0)
    # agreement of 0.5 is exactly what chance gives here
    assert cohens_kappa([0, 0, 1, 1], [0, 1, 0, 1]) == pytest.approx(0.0)
