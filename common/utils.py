"""Plumbing shared across days: seeds, device, saving, and reusing earlier days.

Learning code belongs in each day's own `src/`. Keep this file boring.
Heavy libraries are imported lazily so that light notebooks stay light.
"""

import importlib.util
import random
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def set_seed(seed):
    """Seed Python, NumPy and PyTorch."""
    import numpy as np
    import torch

    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def get_device():
    """Return "mps", "cuda" or "cpu", whichever is the best available."""
    import torch

    if torch.accelerator.is_available():
        return torch.accelerator.current_accelerator().type
    return "cpu"


def save_figure(fig, path, dpi=200):
    """Save a Matplotlib figure, creating the parent folder if needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    return path


def save_results(rows, path):
    """Write a list of dicts (one per run) to CSV and return the DataFrame."""
    import pandas as pd

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    frame = pd.DataFrame(rows)
    frame.to_csv(path, index=False)
    return frame


def load_config(path):
    """Read a YAML configuration file into a dict."""
    import yaml

    return yaml.safe_load(Path(path).read_text())


def load_day_module(day, relative_path):
    """Import one file from another day, e.g. load_day_module(1, "src/training.py").

    Every day has a package called `src`, so a normal import can only see one of
    them. The loaded file must not itself import from its day's `src`.
    """
    matches = sorted(REPO_ROOT.glob(f"day-{int(day):02d}-*"))
    if not matches:
        raise FileNotFoundError(f"No folder found for day {day}")
    path = matches[0] / relative_path
    if not path.is_file():
        raise FileNotFoundError(path)
    name = f"day{int(day):02d}_{path.stem}"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
