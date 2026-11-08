"""Runs one case through the real recommend_products, on Claude Haiku 5.5 called with `claude -p`, no tools.

A case with "scripted_answer" in its input swaps the model for that fixed answer (no paid call): it tests
the code around the model, the constrained lines of the charter, through the real function.
"""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, where seam.py lives
sys.path.insert(0, str(Path(__file__).resolve().parent))

from catalogs import build  # noqa: E402
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005  # dollars per call, the estimate before a run; the real cost is read from the CLI


def run(case_input):
    catalog = build(all_out_of_stock=case_input.get("all_out_of_stock", False))
    scripted = case_input.get("scripted_answer")
    calls = []
    paid = [0.0]
    tokens = [0]

    def model(prompt):
        if scripted is not None:
            calls.append(prompt)
            return scripted
        proc = subprocess.run(
            [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        )
        calls.append(prompt)  # counted once the call is made: a failed call is not retried
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
        data = json.loads(proc.stdout)
        paid[0] += data.get("total_cost_usd") or 0.0
        usage = data.get("usage", {})
        tokens[0] += (usage.get("input_tokens", 0) + usage.get("output_tokens", 0)
                      + usage.get("cache_read_input_tokens", 0) + usage.get("cache_creation_input_tokens", 0))
        return data["result"]

    start = time.perf_counter()
    picks, error = None, None
    try:
        picks = recommend_products(case_input["query"], catalog, model, limit=case_input.get("limit", 5))
    except ValueError as exc:
        error = f"ValueError: {exc}"
    return {
        "output": {"picks": picks, "error": error, "calls": len(calls), "prompt": calls[0] if calls else None},
        "cost": paid[0],
        "tokens": tokens[0] or None,
        "seconds": time.perf_counter() - start,
    }
