# Day 04 — LLM internals and inference

**Date:** 27 December 2026  
**Sprint:** 24 December 2026 – 3 January 2027

## Start here

Extra packages for today: `pip install transformers`

1. Work through tokenization, sampling and the KV cache in `notebooks/day04_inference_benchmark.ipynb`.
2. Replace the example in `prompts/benchmark_prompts.jsonl` with your fixed prompts.
3. Complete `run_once` and `warm_up` in `scripts/benchmark_ollama.py`, then run it with Ollama running.
4. Return to the notebook to analyse `results/benchmark.csv`.

## Learning objectives
- Understand tokenization, next-token prediction and sampling.
- Distinguish prefill from autoregressive decoding.
- Understand KV caching, context length, quantization and memory trade-offs.

## Experiments
Benchmark two or more locally available models or quantization variants. Keep prompts and generation settings fixed.

Record:
- Model identifier and quantization.
- Prompt length and generated token count.
- Time to first token, if measurable.
- Tokens per second.
- Peak memory or system memory observations.
- Output quality on a small fixed prompt set.

## Files
```text
day-04-llm-internals-and-inference/
├── README.md
├── notebooks/
│   └── day04_inference_benchmark.ipynb
├── prompts/
│   └── benchmark_prompts.jsonl
├── scripts/
│   └── benchmark_ollama.py
├── results/
└── reports/
    └── inference_tradeoffs.md
```

## Deliverables
- Repeatable benchmark script.
- Results table and plots.
- Explanation of the speed/memory/quality trade-offs.

## Questions
- How does quantization affect memory and latency?
- How does prompt length affect prefill and generation?
- What does KV caching save, and what memory does it consume?

## Resources
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [Ollama documentation](https://docs.ollama.com/)

## Completion checklist
- [ ] Fixed benchmark prompts prepared
- [ ] Models and configurations recorded
- [ ] Inference measurements collected
- [ ] Trade-offs analysed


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
