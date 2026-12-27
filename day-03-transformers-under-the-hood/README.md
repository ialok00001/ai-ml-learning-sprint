# Day 03 — Transformers under the hood

**Date:** 26 December 2026  
**Sprint:** 24 December 2026 – 3 January 2027

## Start here

1. Start with `notebooks/day03_attention_from_scratch.ipynb`.
2. Complete `src/attention.py` until its tests pass: `pytest day-03-transformers-under-the-hood`.
3. Continue with `notebooks/day03_positional_encoding.ipynb` and `src/positional.py`.

## Learning objectives
- Understand Query, Key and Value projections and scaled dot-product attention.
- Understand multi-head attention, causal masks and positional information.
- Explore decoder-only Transformer blocks and residual connections.

## Experiments
1. Implement scaled dot-product attention with tensor operations.
2. Visualize attention weights for a tiny sequence.
3. Compare causal and non-causal masks.
4. Compare sinusoidal and learned positional embeddings; optionally explore RoPE.
5. Vary head count while keeping total embedding dimension fixed.

## Files
```text
day-03-transformers-under-the-hood/
├── README.md
├── notebooks/
│   ├── day03_attention_from_scratch.ipynb
│   └── day03_positional_encoding.ipynb
├── src/
│   ├── attention.py
│   └── positional.py
├── tests/
│   ├── test_attention.py
│   └── test_positional.py
├── figures/
└── reports/
    └── transformer_ablations.md
```

## Deliverables
- Attention implementation with shape comments and tests.
- Attention visualizations.
- Ablation report.

## Questions
- What does each attention head appear to specialize in?
- What changes when causal masking is removed?
- What are the computational and representational trade-offs of head count?

## Resources
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- [nanoGPT](https://github.com/karpathy/nanoGPT)

## Completion checklist
- [ ] Scaled dot-product attention implemented
- [ ] Masks tested
- [ ] Positional encoding compared
- [ ] Attention visualized
- [ ] Findings documented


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
