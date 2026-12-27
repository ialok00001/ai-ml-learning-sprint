"""Benchmark local Ollama models on a fixed prompt set.

Run from the repository root, with Ollama running:

    python day-04-llm-internals-and-inference/scripts/benchmark_ollama.py \
        --models MODEL_A MODEL_B --repeats 3

The command line, prompt loading and CSV output are ready. The measurement
itself, `run_once`, is yours to write.
"""

import argparse
import csv
import json
from pathlib import Path

DAY_DIR = Path(__file__).resolve().parents[1]
OLLAMA_URL = "http://localhost:11434"

FIELDS = [
    "model",
    "prompt_id",
    "repeat",
    "prompt_tokens",
    "generated_tokens",
    "time_to_first_token_s",
    "prefill_tokens_per_s",
    "decode_tokens_per_s",
    "total_s",
    "response",
]


def load_prompts(path):
    """Read one JSON object per line, each with an "id" and a "prompt"."""
    lines = Path(path).read_text().splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def run_once(model, prompt, options):
    """Send one prompt and return the measured fields of FIELDS as a dict.

    Leave out model, prompt_id and repeat: main() fills those in.

    Hints
    - POST {OLLAMA_URL}/api/generate with "stream": true gives one JSON object
      per line. Time the first one that has text for time to first token.
    - The last object ("done": true) has prompt_eval_count, eval_count and the
      matching prompt_eval_duration, eval_duration, in nanoseconds.
    - "Thinking" models may stream reasoning separately from the answer. Decide
      how to count it, and record that decision.
    """
    raise NotImplementedError("run_once")


def warm_up(model):
    """Load the model into memory so that load time does not skew the first run."""
    raise NotImplementedError("warm_up")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--models", nargs="+", required=True)
    parser.add_argument(
        "--prompts", type=Path, default=DAY_DIR / "prompts" / "benchmark_prompts.jsonl"
    )
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--max-tokens", type=int, default=128)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--output", type=Path, default=DAY_DIR / "results" / "benchmark.csv"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    prompts = load_prompts(args.prompts)
    options = {
        "temperature": args.temperature,
        "seed": args.seed,
        "num_predict": args.max_tokens,
    }

    rows = []
    for model in args.models:
        warm_up(model)
        for repeat in range(args.repeats):
            for item in prompts:
                measured = run_once(model, item["prompt"], options)
                rows.append(
                    {"model": model, "prompt_id": item["id"], "repeat": repeat, **measured}
                )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {args.output}")


if __name__ == "__main__":
    main()
