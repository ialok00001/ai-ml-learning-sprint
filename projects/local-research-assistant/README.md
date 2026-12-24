# Local Research Assistant

A locally runnable assistant that searches a curated collection of technical documents, retrieves evidence and generates answers with source references.

## Planned capabilities

- Local LLM inference.
- Sparse, dense and hybrid retrieval.
- Configurable chunking and reranking.
- RAG with source references.
- Evaluation dataset, metrics and error analysis.
- Bounded tool use.
- FastAPI interface.

## Design constraints

- Prefer local inference and transparent components.
- Keep tool permissions narrow.
- Do not claim an answer is grounded unless supporting evidence is available.
- Evaluate retrieval and generation separately.
- Record model, dataset and software licences.

## Status

In progress — built from Days 4–8 and Day 11.

## Reproduction

Add exact model identifiers, Ollama setup, corpus preparation, configuration and run commands as the implementation develops.
