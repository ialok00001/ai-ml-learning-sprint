# Day 01 — Neural-network fundamentals

**Date:** 24 December 2026  
**Sprint:** 24 December 2026 – 3 January 2027

## Start here

1. Read or rerun `notebooks/day01_neural_network_fundamentals.ipynb`. Every comparison uses the validation set; the test set is loaded once, in section 9.
2. Write up the results in `reports/optimizer_comparison.md`.

Finished runs are saved in `results/runs/` and reused. Delete that folder after changing the model, data or training code.

## Learning objectives
- Understand tensors, autograd and computation graphs.
- Explain forward propagation, loss, backpropagation and parameter updates.
- Write a transparent PyTorch training and evaluation loop.

## Main experiment
Train an MLP on Fashion-MNIST (784 → 256 → 128 → 10) using cross-entropy loss. Compare SGD, SGD with momentum and Adam from the same initial weights.

## Files
```text
day-01-neural-network-fundamentals/
├── README.md
├── notebooks/
│   └── day01_neural_network_fundamentals.ipynb
├── src/
│   └── training.py
├── results/
│   ├── learning_rate.csv
│   └── runs/              # one JSON file per training run (not in Git)
├── figures/
└── reports/
    └── optimizer_comparison.md
```

## Deliverables
- Working notebook with manual training loop.
- Training/validation loss and accuracy curves.
- Confusion matrix and test-set evaluation.
- Optimizer comparison, ideally repeated across multiple seeds.
- Written analysis using `../../templates/experiment-report.md`.

## Questions
1. Do the optimizers converge at different speeds?
2. Does the fastest-converging optimizer generalize best?
3. How sensitive are the conclusions to learning rate and random seed?

## Resources
- [PyTorch: Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html)
- [Autograd tutorial](https://docs.pytorch.org/tutorials/beginner/introyt/autogradyt_tutorial.html)
- [3Blue1Brown: Neural networks](https://www.3blue1brown.com/topics/neural-networks)

## Completion checklist
- [ ] Environment and MPS checked
- [ ] Manual autograd example verified analytically
- [ ] MLP implemented and trained
- [ ] Optimizers compared fairly
- [ ] Results and limitations documented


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
