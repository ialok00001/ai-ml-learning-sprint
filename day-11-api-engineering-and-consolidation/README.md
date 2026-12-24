# Day 11 — API engineering and consolidation

**Date:** 3 January 2027  
**Sprint:** 24 December 2026 – 3 January 2027

## Learning objectives
- Expose an ML/LLM workflow through a clean API.
- Understand request validation, error handling, logging and latency measurement.
- Add basic tests and reproducible run instructions.
- Review the sprint and choose a deeper follow-up project.

## Main experiment
Wrap the local research assistant/RAG pipeline in FastAPI.

Suggested endpoints:
- `GET /health`
- `POST /query`

The query response should include the answer, retrieved source references and basic timing metadata. Keep the model and retrieval configuration explicit.

## Suggested contents
```text
day-11-api-engineering-and-consolidation/
├── README.md
├── app/
│   ├── main.py
│   ├── schemas.py
│   └── services.py
├── tests/
├── configs/
└── reports/
    └── sprint_retrospective.md
```

## Deliverables
- Locally runnable FastAPI application.
- Input validation and useful error responses.
- Basic tests and logs.
- Architecture diagram or explanation.
- Final sprint retrospective and next-step plan.

## Questions
- What fails when the model is unavailable?
- How are latency and errors observed?
- Can another developer reproduce the application from the README?

## Resources
- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/)

## Completion checklist
- [ ] API endpoints implemented
- [ ] Request/response schemas defined
- [ ] Error handling and logging added
- [ ] Tests pass
- [ ] Run instructions verified
- [ ] Sprint retrospective completed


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
