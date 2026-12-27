"""Retrievers with one shared interface, so they can be compared fairly.

    retriever.fit(documents)            # list[str]
    retriever.search(query, k)          # list[(document_index, score)], best first

Keep this file free of imports from `src`: Day 6 loads it on its own.
"""


class TfidfRetriever:
    """Hint: TfidfVectorizer + cosine similarity."""

    def fit(self, documents):
        raise NotImplementedError("TfidfRetriever.fit")

    def search(self, query, k=5):
        raise NotImplementedError("TfidfRetriever.search")


class BM25Retriever:
    """Write this one by hand: term frequency, IDF and length normalisation."""

    def __init__(self, k1=1.5, b=0.75):
        self.k1 = k1  # how quickly repeated terms stop helping
        self.b = b  # how strongly long documents are penalised

    def fit(self, documents):
        raise NotImplementedError("BM25Retriever.fit")

    def search(self, query, k=5):
        raise NotImplementedError("BM25Retriever.search")


class DenseRetriever:
    """Sentence embeddings + cosine similarity."""

    def __init__(self, model_name):
        self.model_name = model_name

    def fit(self, documents):
        raise NotImplementedError("DenseRetriever.fit")

    def search(self, query, k=5):
        raise NotImplementedError("DenseRetriever.search")


def reciprocal_rank_fusion(rankings, k=60):
    """Combine several ranked lists of document indices into one (hybrid search).

    rankings: list of lists, each best first
    returns:  list[(document_index, fused_score)], best first
    Why fuse ranks rather than add raw scores?
    """
    raise NotImplementedError("reciprocal_rank_fusion")
