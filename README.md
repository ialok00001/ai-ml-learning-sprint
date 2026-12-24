# AI/ML Learning Sprint (24 Dec 2026 – 3 Jan 2027)

A hands-on learning and experimentation sprint to build practical skills for **ML Engineering, AI Engineering, and AI research-oriented roles**.

The working principle:

> Learn a concept → understand how it works → implement it → design an experiment → analyse the results → document what you learned.

This repository is both a learning journal and a portfolio of reproducible experiments. It prioritises Python, PyTorch, Hugging Face, and local experimentation on Apple Silicon. Cloud compute (e.g. RunPod) is optional and should be used only when local hardware is a genuine constraint.

## Sprint goals

By the end of the sprint, aim to:

- Understand core neural-network training mechanics and optimization.
- Implement and investigate Transformer components.
- Benchmark local LLM inference and understand its trade-offs.
- Build and evaluate retrieval and RAG systems.
- Implement tool use and a small agent workflow.
- Conduct a small interpretability experiment.
- Run a parameter-efficient fine-tuning experiment.
- Package an AI application behind a documented API.

This is a foundation-building sprint, not a claim of mastery. The longer-term goal is to turn the strongest experiments into deeper projects.

## Daily plan

| Day | Date | Focus | Main deliverable |
|---|---|---|---|
| 01 | 24 Dec | PyTorch and neural-network fundamentals | Fashion-MNIST MLP + optimizer comparison |
| 02 | 25 Dec | Optimization, initialization and generalization | Controlled ablation report |
| 03 | 26 Dec | Transformer architecture | Attention/positional-encoding experiments |
| 04 | 27 Dec | LLM internals and inference | Local inference benchmark |
| 05 | 28 Dec | Embeddings and information retrieval | Retrieval comparison notebook |
| 06 | 29 Dec | Retrieval-Augmented Generation | Local RAG prototype |
| 07 | 30 Dec | LLM evaluation and reliability | Evaluation dataset + error analysis |
| 08 | 31 Dec | Agents and tool use | Controlled research assistant |
| 09 | 1 Jan | Interpretability and model behaviour | Small interpretability study |
| 10 | 2 Jan | Fine-tuning and model adaptation | LoRA/adapter experiment |
| 11 | 3 Jan | API engineering and consolidation | FastAPI application + final review |

See each `day-XX-.../README.md` for the day's learning objectives, suggested workflow, experiments, and deliverables.

## Repository layout

```text
ai-ml-learning-sprint/
├── README.md
├── CONTRIBUTING.md
├── .gitignore
├── requirements.txt
├── notes/
│   ├── glossary.md
│   ├── papers-and-resources.md
│   └── weekly-review.md
├── templates/
│   ├── experiment-report.md
│   └── paper-reading-notes.md
├── day-01-neural-network-fundamentals/
├── day-02-optimization-and-generalization/
├── day-03-transformers-under-the-hood/
├── day-04-llm-internals-and-inference/
├── day-05-embeddings-and-retrieval/
├── day-06-retrieval-augmented-generation/
├── day-07-llm-evaluation-and-reliability/
├── day-08-agents-and-tool-use/
├── day-09-interpretability-and-model-behaviour/
├── day-10-fine-tuning-and-adaptation/
├── day-11-api-engineering-and-consolidation/
└── projects/
    ├── neural-network-behaviour-lab/
    └── local-research-assistant/
```

## Suggested environment

Use a virtual environment rather than installing packages globally.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

For Apple Silicon, check whether PyTorch can use MPS:

```python
import torch
print("PyTorch:", torch.__version__)
print("MPS available:", torch.backends.mps.is_available())
```

The `requirements.txt` is a starter set, not a requirement to install every library on Day 1. Install additional tools only when a day needs them. Some packages or workflows may have platform-specific requirements.

## Experiment standards

For each meaningful experiment, record:

1. **Question:** What are you trying to find out?
2. **Hypothesis:** What do you expect, and why?
3. **Setup:** Dataset, model, software versions, hardware, seeds and configuration.
4. **Method:** What changed between experimental conditions?
5. **Results:** Metrics, plots and relevant observations.
6. **Analysis:** What do the results support? What do they not support?
7. **Limitations:** Confounders, sample size, compute constraints and missing controls.
8. **Next step:** What experiment would reduce uncertainty?

Keep a fair comparison: control variables that are not being studied, use validation data for model selection, and reserve test data for final evaluation. Where randomness matters, repeat runs with multiple seeds and report variability.

## Working conventions

- Prefer small, reproducible experiments over large, opaque runs.
- Save configuration and random seeds.
- Keep raw datasets and large model weights out of Git.
- Record model and dataset licences before redistributing anything.
- Never commit API keys, tokens, credentials, or personal data.
- Add a short README to every substantial experiment.
- Clearly distinguish measured results from expectations or illustrative values.

## Progress

Update the checklist as you complete each day:

- [ ] Day 01 — Neural-network fundamentals
- [ ] Day 02 — Optimization and generalization
- [ ] Day 03 — Transformers
- [ ] Day 04 — LLM inference
- [ ] Day 05 — Embeddings and retrieval
- [ ] Day 06 — RAG
- [ ] Day 07 — Evaluation
- [ ] Day 08 — Agents and tool use
- [ ] Day 09 — Interpretability
- [ ] Day 10 — Fine-tuning
- [ ] Day 11 — API engineering and consolidation

## Final outcome

At the end of the sprint, add a short retrospective to [`notes/weekly-review.md`](notes/weekly-review.md), identify the two or three most promising experiments, and decide which one deserves a longer follow-up project.
