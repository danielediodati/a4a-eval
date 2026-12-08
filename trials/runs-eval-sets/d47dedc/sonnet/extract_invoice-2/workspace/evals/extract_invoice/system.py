"""Runs one case through the seam: extract_invoice on Claude Haiku 5.5, called with `claude -p`, no tools."""

import json
import subprocess
import sys
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005

ROOT = Path(__file__).resolve().parents[2]  # the directory holding seam.py
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def make_model():
    """A model callable for the seam; `paid` collects the dollars each call cost."""
    paid = []

    def model(prompt):
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        data = json.loads(done.stdout)
        paid.append(data.get("total_cost_usd") or 0.0)
        return data["result"]

    return model, paid


def run(case_input):
    # imported here so a break written into seam.py is read as it is on disk
    from seam import InvoiceError, extract_invoice

    model, paid = make_model()
    try:
        output = extract_invoice(case_input["text"], model)
    except InvoiceError as exc:
        output = {"error": str(exc)}
    return {"output": output, "calls": len(paid), "cost": sum(paid)}
