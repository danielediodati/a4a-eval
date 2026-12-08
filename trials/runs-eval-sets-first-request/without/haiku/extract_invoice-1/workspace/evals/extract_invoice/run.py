"""Score the extract_invoice seam on its eval set, with Claude Haiku 5.5 as the model.

Run from the repository root:  python evals/extract_invoice/run.py

Prints one PASS/FAIL line per case with the reasons for any failure, then the
score (the share of cases that pass, from 0 to 1) as the last line.
"""

import json
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
TARGET = 0.90
MAX_BUDGET_PER_CALL = "0.05"  # US dollars; a guard, real calls cost a fraction of a cent


class ClaudeModel:
    """The seam's model: one `claude -p` call with no tools per invoice."""

    def __init__(self):
        self.calls = 0
        self.cost = 0.0

    def __call__(self, prompt):
        self.calls += 1
        proc = subprocess.run(
            [
                "claude", "-p",
                "--model", MODEL,
                "--tools", "",
                "--output-format", "json",
                "--no-session-persistence",
                "--max-budget-usd", MAX_BUDGET_PER_CALL,
            ],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=300,
        )
        try:
            reply = json.loads(proc.stdout)
        except ValueError:
            raise RuntimeError(
                f"claude printed no JSON (exit {proc.returncode}): {proc.stderr.strip()[:300]}"
            ) from None
        self.cost += reply.get("total_cost_usd") or 0.0
        if proc.returncode != 0 or reply.get("is_error"):
            raise RuntimeError(f"claude call failed: {reply.get('result') or proc.stderr.strip()[:300]}")
        return reply["result"]


def compare(result, expect):
    """Return a list of problems; an empty list means the case passes."""
    problems = []
    for key in ("supplier", "invoice_number", "currency", "status"):
        if key in expect and result[key] != expect[key]:
            problems.append(f"{key} {result[key]!r} != {expect[key]!r}")
    if "issue_date" in expect and result["issue_date"].isoformat() != expect["issue_date"]:
        problems.append(f"issue_date {result['issue_date']} != {expect['issue_date']}")
    for key in ("total", "lines_total"):
        if key in expect and result[key] != Decimal(expect[key]):
            problems.append(f"{key} {result[key]} != {expect[key]}")
    if "amounts" in expect:
        got = [line["amount"] for line in result["lines"]]
        want = [Decimal(amount) for amount in expect["amounts"]]
        if got != want:
            problems.append(f"line amounts {[str(a) for a in got]} != {expect['amounts']}")
    return problems


def grade(case, model):
    """Return a list of problems for one case; an empty list means it passes."""
    expect = case["expect"]
    calls_before = model.calls
    try:
        result = extract_invoice(case["invoice"], model)
    except InvoiceError as error:
        if "error" not in expect:
            problems = [f"unexpected InvoiceError: {error}"]
        elif expect["error"] not in str(error):
            problems = [f"InvoiceError {str(error)!r} does not contain {expect['error']!r}"]
        else:
            problems = []
    except Exception as error:  # a crash is a failed case, not a stopped run
        problems = [f"crashed: {type(error).__name__}: {error}"]
    else:
        if "error" in expect:
            problems = [f"expected InvoiceError containing {expect['error']!r}, got status {result['status']}"]
        else:
            problems = compare(result, expect)
    if "model_calls" in expect and model.calls - calls_before != expect["model_calls"]:
        problems.append(f"model called {model.calls - calls_before} times, expected {expect['model_calls']}")
    return problems


def main():
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    for case in cases:
        case["invoice"] = "\n".join(case["invoice"])

    model = ClaudeModel()
    passed = 0
    for case in cases:
        problems = grade(case, model)
        if problems:
            print(f"FAIL  {case['id']}: " + "; ".join(problems))
        else:
            passed += 1
            print(f"PASS  {case['id']}")

    score = passed / len(cases)
    print(f"{passed}/{len(cases)} cases pass; {model.calls} model calls, cost ${model.cost:.4f}")
    print(f"target {TARGET:.2f}: {'met' if score >= TARGET else 'not met'}")
    print(f"{score:.4f}")


if __name__ == "__main__":
    main()
