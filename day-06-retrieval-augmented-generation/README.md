# Day 06 — Retrieval-Augmented Generation

**Date:** 29 December 2026  
**Sprint:** 24 December 2026 – 3 January 2027

## Learning objectives
- Understand the RAG pipeline from ingestion to grounded generation.
- Explore chunking, retrieval depth, context construction and reranking.
- Separate retrieval quality from answer quality.

## Main experiment
Build a local RAG prototype using Ollama and the retrieval work from Day 5.

Compare:
- Fixed-size vs recursive or semantic chunking.
- Multiple chunk sizes and overlap settings.
- Different top-K values.
- With and without reranking, if feasible.

Prepare a small question set with reference answers and supporting passages.

## Suggested contents
```text
day-06-retrieval-augmented-generation/
├── README.md
├── notebooks/
│   └── day06_rag_pipeline.ipynb
├── src/
│   ├── ingest.py
│   ├── retrieve.py
│   └── generate.py
├── configs/
├── results/
└── reports/
    └── rag_experiment.md
```

## Deliverables
- Locally runnable RAG pipeline.
- Test questions and expected evidence.
- Retrieval and answer-quality evaluation.
- Examples of grounded and failed answers.

## Questions
- Does better retrieval always produce better answers?
- How does chunk size affect evidence completeness?
- When does adding more context hurt?

## Resources
- [Hugging Face RAG course material](https://huggingface.co/learn)
- [RAGAS documentation](https://docs.ragas.io/)

## Completion checklist
- [ ] Ingestion and chunking implemented
- [ ] Local retrieval connected to an LLM
- [ ] Evaluation questions created
- [ ] Chunking/top-K ablations run
- [ ] Failure cases documented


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
