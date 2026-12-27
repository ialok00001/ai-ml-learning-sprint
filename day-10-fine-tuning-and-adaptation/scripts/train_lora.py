"""Fine-tune a small model with LoRA.

    python day-10-fine-tuning-and-adaptation/scripts/train_lora.py

Evaluate the base model first: without a baseline there is nothing to compare.
"""

import argparse
import sys
from pathlib import Path

DAY_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DAY_DIR.parent))

from common import load_config


def load_model_and_tokenizer(config):
    raise NotImplementedError("load_model_and_tokenizer")


def add_lora(model, config):
    """Wrap the model with adapters and print trainable vs total parameters."""
    raise NotImplementedError("add_lora")


def load_splits(config):
    """Return tokenised (train, validation) sets. Leave the test set alone."""
    raise NotImplementedError("load_splits")


def train(model, tokenizer, train_set, validation_set, config):
    """Train, log both losses, and save only the adapter."""
    raise NotImplementedError("train")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--config", type=Path, default=DAY_DIR / "configs" / "lora.yaml")
    config = load_config(parser.parse_args().config)

    model, tokenizer = load_model_and_tokenizer(config)
    model = add_lora(model, config)
    train_set, validation_set = load_splits(config)
    train(model, tokenizer, train_set, validation_set, config)


if __name__ == "__main__":
    main()
