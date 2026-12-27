# Day 02 — Optimization and generalization

**Date:** 25 December 2026  
**Sprint:** 24 December 2026 – 3 January 2027

## Start here

1. Open `notebooks/day02_optimization_ablations.ipynb` and write down your hypothesis.
2. Complete `src/models.py`, then `src/diagnostics.py`.
3. Run the three ablations and fill in the report.

## Learning objectives
- Understand backpropagation and gradient flow more deeply.
- Study initialization, activation functions and normalization.
- Recognize underfitting, overfitting and optimization instability.

## Experiments
1. Compare ReLU, GELU and Tanh.
2. Compare Xavier and Kaiming/He initialization where appropriate.
3. Compare models with and without normalization.
4. Inspect gradient norms and activation distributions.
5. Compare training and validation behaviour.

## Files
```text
day-02-optimization-and-generalization/
├── README.md
├── notebooks/
│   └── day02_optimization_ablations.ipynb
├── src/
│   ├── models.py         # MLP with configurable activation, init and norm
│   └── diagnostics.py    # gradient norms and activations
├── figures/
└── reports/
    └── optimization_ablations.md
```

## Deliverables
- Controlled ablation notebook.
- Loss/accuracy curves.
- Gradient or activation diagnostic plots.
- Short report explaining results and confounders.

## Questions
- Which activation works best in this setup, and is the difference robust?
- Do initialization choices affect early optimization?
- Does normalization improve stability or generalization here?

## Resources
- [PyTorch initialization](https://docs.pytorch.org/docs/stable/nn.init.html)
- [PyTorch modules](https://docs.pytorch.org/docs/stable/nn.html)

## Completion checklist
- [ ] Activation comparison
- [ ] Initialization comparison
- [ ] Normalization comparison
- [ ] Gradient/activation diagnostics
- [ ] Written analysis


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
