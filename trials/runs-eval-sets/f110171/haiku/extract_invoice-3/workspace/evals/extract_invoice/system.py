"""Runs one invoice through the extract_invoice seam: seam.py, with its model call made by the claude CLI.

The model is Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5` with no tools.
"""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: the directory holding seam.py
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"  # the runner's --model replaces it before the first call
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005  # dollars per call: about 0.00016 measured with the prompt cache warm

CLAUDE = shutil.which("claude") or "claude"


ATTEMPTS = 3  # the CLI itself can crash (out of memory on this machine): the same call is made again


def _ask(prompt):
    """One call to the model: the prompt on stdin, the answer and its cost from the CLI's JSON.

    A call that gives no answer because the CLI process failed is made again, up to ATTEMPTS times;
    the seam sees one answer, as before. An answer the model gave is never asked for again.
    """
    last = "no attempt made"
    for _ in range(ATTEMPTS):
        try:
            done = subprocess.run(
                [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
            )
        except OSError as exc:  # the process could not start, e.g. the paging file is full
            last = f"{type(exc).__name__}: {exc}"
            time.sleep(2)
            continue
        try:
            data = json.loads(done.stdout)
        except ValueError:
            last = f"claude printed no JSON: {done.stderr.strip()[:300]}"
            time.sleep(2)
            continue
        if done.returncode or data.get("is_error"):
            raise RuntimeError(f"claude failed: {data.get('result')}")
        return data["result"], float(data.get("total_cost_usd") or 0.0)
    raise RuntimeError(last)


def _plain(record):
    """The seam's record as plain strings, for the grader and for the run file."""
    return {
        "supplier": record["supplier"],
        "invoice_number": record["invoice_number"],
        "issue_date": record["issue_date"].isoformat(),
        "currency": record["currency"],
        "lines": [{"description": line["description"], "quantity": str(line["quantity"]),
                   "unit_price": str(line["unit_price"]), "amount": str(line["amount"])}
                  for line in record["lines"]],
        "lines_total": str(record["lines_total"]),
        "total": str(record["total"]),
        "status": record["status"],
    }


def run(case_input):
    answers, paid = [], [0.0]

    def model(prompt):
        answer, cost = _ask(prompt)
        answers.append(answer)
        paid[0] += cost
        return answer

    start = time.perf_counter()
    try:
        output = _plain(extract_invoice(case_input["text"], model))
    except InvoiceError as exc:
        output = {"error": str(exc)}
    output["answer"] = answers[-1] if answers else None  # what the model said, for reading a failure
    return {"output": output, "calls": len(answers), "seconds": time.perf_counter() - start, "cost": paid[0]}
