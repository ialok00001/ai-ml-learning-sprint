# Working in this repository

This is a personal learning and experimentation repository. The goal is clarity and reproducibility, not production-grade abstraction for every notebook.

## Naming

- Notebooks: `01_topic_name.ipynb`
- Python modules: `src/module_name.py`
- Figures: `figures/figure_description.png`
- Reports: `reports/experiment_name.md`
- Configurations: `configs/experiment_name.yaml`

## Before committing an experiment

- [ ] Notebook runs from top to bottom (or documents any skipped expensive cells).
- [ ] Random seeds and important configuration are recorded.
- [ ] Dataset source and licence are documented.
- [ ] Train/validation/test separation is respected.
- [ ] Plots have labels, units and legends where appropriate.
- [ ] Results are actual measurements, not placeholders.
- [ ] Limitations and follow-up questions are recorded.
- [ ] No secrets, credentials, private data, datasets or model weights are committed.

## Notebook hygiene

Keep notebooks focused. Move reusable code into `src/` when it becomes useful in more than one notebook. Clear huge outputs before committing if they make the notebook difficult to review.
