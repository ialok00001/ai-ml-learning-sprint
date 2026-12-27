# Day 05 — Embeddings and information retrieval

**Date:** 28 December 2026  
**Sprint:** 24 December 2026 – 3 January 2027

## Start here

Extra packages for today: `pip install sentence-transformers`

1. Collect the corpus and queries, and describe them in `data/README.md`.
2. Complete `src/metrics.py` first: `pytest day-05-embeddings-and-retrieval`.
3. Complete `src/retrievers.py` and compare the methods in the notebook.

## Learning objectives
- Understand sparse and dense representations.
- Compare TF-IDF, BM25 and embedding-based retrieval.
- Learn cosine similarity, approximate nearest-neighbour search and reranking.

## Main experiment
Build a retrieval benchmark over a small corpus (e.g. 100–300 technical documents or abstracts). Create a query set with known relevant documents.

Compare:
1. TF-IDF baseline.
2. BM25.
3. Dense sentence embeddings.
4. Hybrid retrieval.

Measure Precision@K, Recall@K and Mean Reciprocal Rank (MRR).

## Files
```text
day-05-embeddings-and-retrieval/
├── README.md
├── data/
│   └── README.md
├── configs/
│   └── retrieval.yaml
├── notebooks/
│   └── day05_retrieval_comparison.ipynb
├── src/
│   ├── retrievers.py
│   └── metrics.py
├── tests/
│   └── test_metrics.py
├── results/
└── reports/
    └── retrieval_benchmark.md
```

## Deliverables
- Document corpus and query/relevance set (or instructions to obtain them).
- Reproducible retrieval methods.
- Metrics and error analysis.

## Questions
- Which method retrieves relevant material at small K?
- Where do lexical and semantic methods complement one another?
- Which queries fail, and why?

## Resources
- [Sentence Transformers](https://www.sbert.net/)
- [FAISS](https://github.com/facebookresearch/faiss)
- [BM25 overview](https://en.wikipedia.org/wiki/Okapi_BM25)

## Completion checklist
- [ ] Corpus and queries prepared
- [ ] Sparse baselines implemented
- [ ] Dense retrieval implemented
- [ ] Metrics computed
- [ ] Failure cases analysed


## Session log

| Session | Time spent | What I completed | Notes |
|---|---:|---|---|
| Learning | | | |
| Implementation | | | |
| Experimentation | | | |
| Review | | | |

## Reflection

- What did I understand well?
- What remains unclear?
- What result surprised me?
- What will I investigate next?
