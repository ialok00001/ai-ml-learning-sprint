# Day 07 — LLM evaluation and reliability

**Date:** 30 December 2026  
**Sprint:** 24 December 2026 – 3 January 2027

## Start here

1. Write the questions in `evals/questions.jsonl` and complete `evals/rubric.md`.
2. Complete `src/evaluation.py`: `pytest day-07-llm-evaluation-and-reliability`.
3. Label a sample by hand, then compare it with the judge in the notebook.

## Learning objectives
- Design evaluation datasets and reliable test procedures.
- Understand retrieval metrics, answer correctness, faithfulness and relevance.
- Use LLM-as-a-judge cautiously and validate it against human-labelled examples.
- Categorize errors rather than relying on a single aggregate score.

## Main experiment
Evaluate the Day 6 RAG system across several configurations. Include retrieval metrics, answer quality, latency and failure rate.

Create an error taxonomy, for example:
- Relevant evidence not retrieved.
- Evidence retrieved but ignored.
- Unsupported claim / hallucination.
- Incomplete answer.
- Ambiguous question.
- Correct refusal or insufficient evidence.

## Files
```text
day-07-llm-evaluation-and-reliability/
├── README.md
├── evals/
│   ├── questions.jsonl
│   └── rubric.md
├── notebooks/
│   └── day07_evaluation_analysis.ipynb
├── src/
│   └── evaluation.py
├── tests/
│   └── test_evaluation.py
├── results/
└── reports/
    └── evaluation_report.md
```

## Deliverables
- Versioned evaluation set.
- Evaluation script and rubric.
- Configuration comparison.
- Error analysis with examples and limitations.

## Questions
- Are automated judge scores aligned with human assessment?
- Which errors are caused by retrieval versus generation?
- How stable are results across repeated runs?

## Resources
- [RAGAS](https://docs.ragas.io/)
- [HELM](https://crfm.stanford.edu/helm/)

## Completion checklist
- [ ] Evaluation set and rubric created
- [ ] Metrics implemented
- [ ] Configurations compared
- [ ] Error taxonomy applied
- [ ] Limitations documented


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
