"""Find the chunks that should support an answer."""


def build_index(chunks, config):
    """Fit a retriever over the chunks.

    Reuse Day 5: common.load_day_module(5, "src/retrievers.py")
    """
    raise NotImplementedError("build_index")


def retrieve(index, question, top_k):
    """Return a list of (chunk, score), best first."""
    raise NotImplementedError("retrieve")


def rerank(question, results, top_k):
    """Optional: reorder the results with a stronger model."""
    raise NotImplementedError("rerank")
