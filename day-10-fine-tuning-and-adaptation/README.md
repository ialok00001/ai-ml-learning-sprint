# Day 10 — Fine-tuning and model adaptation

**Date:** 2 January 2027  
**Sprint:** 24 December 2026 – 3 January 2027

## Learning objectives
- Understand transfer learning and parameter-efficient fine-tuning.
- Explain LoRA adapters and the low-rank update intuition.
- Prepare a small training dataset and evaluate before/after behaviour.
- Understand overfitting and catastrophic forgetting risks.

## Main experiment
Run a small LoRA fine-tuning experiment on an appropriately licensed, lightweight pretrained model and dataset.

Record:
- Base model and licence.
- Dataset source and licence.
- Trainable parameters versus total parameters.
- Training configuration and resource use.
- Before/after evaluation on a held-out set.

On Apple Silicon, investigate MLX-LM if compatible with the chosen model. If local setup or memory is a blocker, use a modest RunPod GPU session. Avoid spending the day debugging a large model.

## Suggested contents
```text
day-10-fine-tuning-and-adaptation/
├── README.md
├── data/
│   └── README.md
├── configs/
├── notebooks/
│   └── day10_lora_finetuning.ipynb
├── scripts/
├── results/
└── reports/
    └── fine_tuning_report.md
```

## Deliverables
- Reproducible fine-tuning configuration.
- Adapter artefact location (do not commit large weights).
- Before/after evaluation.
- Model card and limitations.

## Questions
- Does fine-tuning improve the target behaviour?
- Does it damage unrelated capabilities?
- How do rank and learning rate affect the outcome?

## Resources
- [PEFT documentation](https://huggingface.co/docs/peft)
- [LoRA paper](https://arxiv.org/abs/2106.09685)
- [MLX-LM](https://github.com/ml-explore/mlx-lm)

## Completion checklist
- [ ] Model and dataset licences checked
- [ ] Baseline evaluation recorded
- [ ] Adapter training completed
- [ ] Held-out evaluation completed
- [ ] Model card/report written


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
