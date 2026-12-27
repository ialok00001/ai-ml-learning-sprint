"""Ranking metrics for one query.

retrieved: document ids, best first
relevant:  set of ids that should have been found
"""


def precision_at_k(retrieved, relevant, k):
    """Share of the top k that is relevant (divide by k)."""
    raise NotImplementedError("precision_at_k")


def recall_at_k(retrieved, relevant, k):
    """Share of all relevant documents that appear in the top k."""
    raise NotImplementedError("recall_at_k")


def reciprocal_rank(retrieved, relevant):
    """1 / rank of the first relevant document, or 0.0 if there is none.

    The mean of this over all queries is MRR.
    """
    raise NotImplementedError("reciprocal_rank")
