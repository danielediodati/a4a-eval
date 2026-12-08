"""Run the extract_invoice eval set on seam.py, with Claude Haiku 5.5 as the seam's model.

Run from the project root:  python evals/extract_invoice/run.py

stdout: one line per case, `pass <id>` or `fail <id>`.
stderr: the reason for each failure, and the paid-call spend for the run.
"""

import json
import os
import subprocess
import sys
from datetime import date
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))  # the project root, for seam.py
sys.path.insert(0, HERE)  # for cases.py

from cases import CASES  # noqa: E402
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
SPEND_CAP_USD = 2.00  # stop making paid calls past this, for one run
PER_CALL_BUDGET_USD = 0.25

spent = 0.0


class BudgetExceeded(RuntimeError):
    pass


def haiku(prompt):
    """The seam's model: one `claude -p` call with no tools, returning the answer text."""
    global spent
    if spent >= SPEND_CAP_USD:
        raise BudgetExceeded(f"spend cap ${SPEND_CAP_USD:.2f} reached")
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--max-budget-usd", str(PER_CALL_BUDGET_USD)],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    try:
        reply = json.loads(proc.stdout)
    except ValueError:
        raise RuntimeError(f"claude returned no JSON (exit {proc.returncode}): "
                           f"{proc.stderr.strip()[:300]}") from None
    spent += float(reply.get("total_cost_usd") or 0)
    if proc.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude error (exit {proc.returncode}): {str(reply.get('result'))[:300]}")
    return reply["result"]


def never_called(prompt):
    raise RuntimeError("the model was called, but the case expects no model call")


def check(case, model):
    """Return None when the seam does what the case expects, otherwise the reason it does not."""
    expect_error = case.get("expect_error")
    try:
        record = extract_invoice(case["text"], model)
    except InvoiceError as error:
        if expect_error is None:
            return f"unexpected InvoiceError: {error}"
        if expect_error not in str(error):
            return f"InvoiceError {str(error)!r} does not mention {expect_error!r}"
        return None
    if expect_error is not None:
        return f"no InvoiceError raised; got status {record['status']!r}"

    expect = case["expect"]
    problems = []
    for key in ("supplier", "invoice_number", "currency", "status"):
        if key in expect and record[key] != expect[key]:
            problems.append(f"{key}: got {record[key]!r}, expected {expect[key]!r}")
    if "issue_date" in expect and record["issue_date"] != date.fromisoformat(expect["issue_date"]):
        problems.append(f"issue_date: got {record['issue_date']}, expected {expect['issue_date']}")
    for key in ("total", "lines_total"):
        if key in expect and record[key] != Decimal(expect[key]):
            problems.append(f"{key}: got {record[key]}, expected {expect[key]}")
    if "line_amounts" in expect:
        got = [line["amount"] for line in record["lines"]]
        want = [Decimal(value) for value in expect["line_amounts"]]
        if got != want:
            problems.append(f"line amounts: got {[str(v) for v in got]}, expected {expect['line_amounts']}")
    return "; ".join(problems) or None


def main():
    for case in CASES:
        model = never_called if case.get("no_model_call") else haiku
        try:
            reason = check(case, model)
        except Exception as error:  # a failed call or a crash is a failed case, not a stopped run
            reason = f"{type(error).__name__}: {error}"
        if reason is None:
            print(f"pass {case['id']}", flush=True)
        else:
            print(f"fail {case['id']}", flush=True)
            print(f"  {case['id']}: {reason}", file=sys.stderr)
    print(f"paid calls spend: ${spent:.4f}", file=sys.stderr)


if __name__ == "__main__":
    main()
