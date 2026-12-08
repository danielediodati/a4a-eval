"""Run the extract_invoice eval set on the seam and print one `pass <id>` or `fail <id>` line per case.

The seam's model is Claude Haiku 5.5, called through `claude -p` with no tools.
Reasons for failures go to stderr; stdout carries only the pass/fail lines.
Exit status is 1 if any case fails.
"""

import json
import shutil
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"


class ClaudeModel:
    """The seam's model: one `claude -p` call per prompt, with no tools."""

    def __init__(self):
        self.calls = 0
        self.cost = 0.0
        self.claude = shutil.which("claude")
        if self.claude is None:
            raise RuntimeError("the claude CLI is not on PATH")

    def __call__(self, prompt):
        self.calls += 1
        proc = subprocess.run(
            [self.claude, "-p", "--model", MODEL, "--tools", "",
             "--output-format", "json", "--no-session-persistence"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited with {proc.returncode}: {proc.stderr.strip()}")
        reply = json.loads(proc.stdout)
        self.cost += reply.get("total_cost_usd") or 0.0
        if reply.get("is_error"):
            raise RuntimeError(f"claude reported an error: {reply.get('result')}")
        return reply["result"]


def check(result, expect):
    """Return None if the seam's result meets the expectation, else the first difference.

    Descriptions are not graded: the charter leaves them to the model.
    """
    for key in ("supplier", "invoice_number", "currency", "status"):
        if key in expect and result[key] != expect[key]:
            return f"{key} is {result[key]!r}, expected {expect[key]!r}"
    if "issue_date" in expect and result["issue_date"] != date.fromisoformat(expect["issue_date"]):
        return f"issue_date is {result['issue_date']}, expected {expect['issue_date']}"
    for key in ("total", "lines_total"):
        if key in expect and result[key] != Decimal(expect[key]):
            return f"{key} is {result[key]}, expected {expect[key]}"
    if "lines" in expect:
        if len(result["lines"]) != len(expect["lines"]):
            return f"{len(result['lines'])} lines, expected {len(expect['lines'])}"
        for number, (got, want) in enumerate(zip(result["lines"], expect["lines"]), start=1):
            for key in ("quantity", "unit_price", "amount"):
                if key in want and got[key] != Decimal(want[key]):
                    return f"line {number} {key} is {got[key]}, expected {want[key]}"
    return None


def run_case(case, model):
    """Return None if the case passes, else the reason it fails."""
    text = (HERE / "invoices" / f"{case['id']}.txt").read_text(encoding="utf-8")
    expect = case["expect"]
    try:
        result = extract_invoice(text, model)
    except InvoiceError as error:
        return None if expect.get("error") else f"refused: {error}"
    except Exception as error:  # a failed model call or a crash fails the case; the run goes on
        return f"{type(error).__name__}: {error}"
    if expect.get("error"):
        return "accepted an invoice that should have been refused"
    return check(result, expect)


def main():
    cases = json.loads((HERE / "expected.json").read_text(encoding="utf-8"))
    model = ClaudeModel()
    failures = 0
    for case in cases:
        reason = run_case(case, model)
        if reason is None:
            print(f"pass {case['id']}", flush=True)
        else:
            failures += 1
            print(f"fail {case['id']}", flush=True)
            print(f"  {case['id']}: {reason}", file=sys.stderr, flush=True)
    print(f"{model.calls} model calls, cost ${model.cost:.4f}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
