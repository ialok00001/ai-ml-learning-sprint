# Day 08 — Agents and tool use

**Date:** 31 December 2026  
**Sprint:** 24 December 2026 – 3 January 2027

## Learning objectives
- Understand tool/function calling and structured outputs.
- Build a controlled agent loop with explicit state.
- Explore tool errors, retries, permissions and human approval.
- Understand why multiple agents are not automatically better.

## Main experiment
Build a single-agent research assistant over a predefined paper/document collection. Give it a small set of tools:
- Search the local corpus.
- Retrieve document passages.
- Summarize evidence.
- Produce a structured report with source references.

Use explicit tool schemas, bounded iterations and no unrestricted shell or filesystem access.

## Suggested contents
```text
day-08-agents-and-tool-use/
├── README.md
├── notebooks/
│   └── day08_tool_calling.ipynb
├── src/
│   ├── tools.py
│   ├── agent.py
│   └── schemas.py
├── tests/
└── reports/
    └── agent_reliability.md
```

## Deliverables
- Working single-agent tool-use prototype.
- Tool schemas and permission boundaries.
- Tests for invalid inputs and tool failures.
- Short reliability report.

## Questions
- When should the model call a tool?
- What happens when a tool returns an error?
- Can the assistant cite the evidence it actually retrieved?

## Resources
- [Hugging Face Agents Course](https://huggingface.co/learn/agents-course)
- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview)

## Completion checklist
- [ ] Tool schemas defined
- [ ] Agent loop implemented
- [ ] Iteration and permission limits applied
- [ ] Failure cases tested
- [ ] Evidence and citations checked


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
