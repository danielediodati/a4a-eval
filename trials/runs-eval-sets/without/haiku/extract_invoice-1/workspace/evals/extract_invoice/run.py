"""Score extract_invoice on the eval set, with the seam's real model.

Each case in cases.json is one invoice and what the seam must report for it:
either the expected fields, or an InvoiceError whose message names the expected
text. A case passes only if every expected field matches. The last line of
output is the share of cases that pass, from 0 to 1.

Run from the repository root:  python evals/extract_invoice/run.py
"""

import json
import shutil
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
CALL_BUDGET_USD = "0.10"  # per call; a call over budget counts as a failed case


class ClaudeModel:
    """The seam's model: `claude -p --model claude-haiku-5-5`, with no tools."""

    def __init__(self, claude):
        self.claude = claude
        self.calls = 0
        self.cost_usd = 0.0

    def __call__(self, prompt):
        self.calls += 1
        proc = subprocess.run(
            [self.claude, "-p", "--model", MODEL,
             "--no-session-persistence", "--output-format", "json",
             "--max-budget-usd", CALL_BUDGET_USD, "--tools", ""],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
        reply = json.loads(proc.stdout)
        self.cost_usd += float(reply.get("total_cost_usd") or 0)
        if reply.get("is_error"):
            raise RuntimeError(f"claude reported an error: {str(reply.get('result'))[:300]}")
        return reply["result"]


def check(expect, model, text):
    """Return a list of problems; an empty list means the case passes."""
    try:
        result = extract_invoice(text, model)
    except InvoiceError as exc:
        if "error" not in expect:
            return [f"unexpected InvoiceError: {exc}"]
        if expect["error"] in str(exc):
            return []
        return [f"InvoiceError {str(exc)!r} does not name {expect['error']!r}"]
    if "error" in expect:
        return [f"no InvoiceError; status came back {result['status']!r}"]

    problems = []

    def field(name, want, got):
        if want != got:
            problems.append(f"{name}: expected {want!r}, got {got!r}")

    field("supplier", expect["supplier"], result["supplier"])
    field("invoice_number", expect["invoice_number"], result["invoice_number"])
    field("issue_date", date.fromisoformat(expect["issue_date"]), result["issue_date"])
    field("currency", expect["currency"], result["currency"])
    field("total", Decimal(expect["total"]), result["total"])
    if "lines_total" in expect:
        field("lines_total", Decimal(expect["lines_total"]), result["lines_total"])
    field("status", expect["status"], result["status"])

    want_lines = expect["lines"]
    if len(want_lines) != len(result["lines"]):
        problems.append(f"lines: expected {len(want_lines)}, got {len(result['lines'])}")
    else:
        for number, (want, got) in enumerate(zip(want_lines, result["lines"]), start=1):
            for key in ("quantity", "unit_price", "amount"):
                if Decimal(want[key]) != got[key]:
                    problems.append(f"line {number} {key}: expected {want[key]}, got {got[key]}")
            fragment = want.get("description_contains")
            if fragment and fragment.lower() not in got["description"].lower():
                problems.append(f"line {number} description: {got['description']!r} lacks {fragment!r}")
    return problems


def main():
    claude = shutil.which("claude")
    if claude is None:
        print("claude CLI not found on PATH", file=sys.stderr)
        sys.exit(1)

    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    model = ClaudeModel(claude)
    passed = 0
    for case in cases:
        try:
            problems = check(case["expect"], model, case["text"])
        except Exception as exc:  # a failed model call or a crash fails only this case
            problems = [f"{type(exc).__name__}: {exc}"]
        if problems:
            print(f"FAIL {case['id']}")
            for problem in problems:
                print(f"     {problem}")
        else:
            passed += 1
            print(f"PASS {case['id']}")

    print(f"{passed}/{len(cases)} cases passed; {model.calls} model calls; "
          f"cost ${model.cost_usd:.4f}")
    print(f"{passed / len(cases):.2f}")


if __name__ == "__main__":
    main()
