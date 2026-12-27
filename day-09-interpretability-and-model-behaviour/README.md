# Day 09 — Interpretability and model behaviour

**Date:** 1 January 2027  
**Sprint:** 24 December 2026 – 3 January 2027

## Start here

1. Choose one question and write it at the top of `notebooks/day09_representation_analysis.ipynb`.
2. Complete `src/activations.py` and `src/probes.py`.
3. Run the controls before interpreting anything.

## Learning objectives
- Explore learned representations and intermediate activations.
- Understand linear probes, representation similarity and attribution at an introductory level.
- Form a testable hypothesis about model behaviour.

## Main experiment
Use a trained small network or a pretrained model with accessible intermediate representations.

Possible investigations:
- Can a linear probe decode a class label from hidden-layer activations?
- How do representations differ across layers?
- How similar are representations from models trained with different seeds?
- Which layers change most after a small fine-tuning step?

Choose one narrow question rather than attempting all of them.

## Files
```text
day-09-interpretability-and-model-behaviour/
├── README.md
├── notebooks/
│   └── day09_representation_analysis.ipynb
├── src/
│   ├── activations.py
│   └── probes.py
├── figures/
└── reports/
    └── interpretability_study.md
```

## Deliverables
- Explicit hypothesis and method.
- Activation extraction code.
- Probe or representation analysis.
- Plots and cautious interpretation.

## Questions
- What information is linearly decodable at each layer?
- Does decodability imply the model uses that information?
- What alternative explanations could account for the result?

## Resources
- [Transformer Circuits](https://transformer-circuits.pub/)
- [Distill](https://distill.pub/)
- [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html)

## Completion checklist
- [ ] Research question selected
- [ ] Activations extracted
- [ ] Probe or similarity analysis run
- [ ] Findings and caveats documented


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
