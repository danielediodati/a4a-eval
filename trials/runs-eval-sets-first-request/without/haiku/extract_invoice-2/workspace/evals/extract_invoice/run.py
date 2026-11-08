"""Run the extract_invoice eval set on the seam and print the share of cases that pass.

Run from the project root:  python evals/extract_invoice/run.py
The model is Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5` with no tools.
The last line of output is the score, from 0 to 1.
"""

import json
import re
import shutil
import subprocess
import sys
import unicodedata
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))  # the project root, where seam.py lives
sys.path.insert(0, str(HERE))

from cases import CASES  # noqa: E402
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PER_CALL_BUDGET_USD = "0.05"
TARGET = 0.90
spent_usd = 0.0


def claude(prompt):
    """The seam's model: one no-tools call to Haiku 5.5, no retry."""
    global spent_usd
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--max-budget-usd", PER_CALL_BUDGET_USD],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    try:
        payload = json.loads(proc.stdout)
    except ValueError:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    spent_usd += payload.get("total_cost_usd") or 0.0
    if proc.returncode != 0 or payload.get("is_error"):
        raise RuntimeError(f"claude failed: {str(payload.get('result'))[:300]}")
    return payload["result"]


def fold(text):
    """Lower-case, drop accents, punctuation and spaces, so names compare loosely."""
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_only = decomposed.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^0-9a-z]", "", ascii_only.lower())


def same_number(got, want):
    try:
        return Decimal(str(got)) == Decimal(want)
    except (InvalidOperation, ValueError):
        return False


def check(expect, result):
    """Return the list of mismatches between the expected record and the result."""
    problems = []

    def want(name, ok, got, expected):
        if not ok:
            problems.append(f"{name}: got {got!r}, want {expected!r}")

    if "supplier" in expect:
        want("supplier", fold(result["supplier"]) == fold(expect["supplier"]),
             result["supplier"], expect["supplier"])
    if "invoice_number" in expect:
        want("invoice_number",
             result["invoice_number"].replace(" ", "").upper()
             == expect["invoice_number"].replace(" ", "").upper(),
             result["invoice_number"], expect["invoice_number"])
    if "issue_date" in expect:
        want("issue_date", result["issue_date"] == date.fromisoformat(expect["issue_date"]),
             str(result["issue_date"]), expect["issue_date"])
    if "currency" in expect:
        want("currency", result["currency"] == expect["currency"],
             result["currency"], expect["currency"])
    if "total" in expect:
        want("total", same_number(result["total"], expect["total"]),
             str(result["total"]), expect["total"])
    if "lines_total" in expect:
        want("lines_total", same_number(result["lines_total"], expect["lines_total"]),
             str(result["lines_total"]), expect["lines_total"])
    if "status" in expect:
        want("status", result["status"] == expect["status"],
             result["status"], expect["status"])
    if "lines" in expect:
        got_lines, want_lines = result["lines"], expect["lines"]
        want("number of lines", len(got_lines) == len(want_lines),
             len(got_lines), len(want_lines))
        for number, (got, wanted) in enumerate(zip(got_lines, want_lines), start=1):
            for key in ("quantity", "unit_price", "amount"):
                if key in wanted:
                    want(f"line {number} {key}", same_number(got[key], wanted[key]),
                         str(got[key]), wanted[key])
    return problems


def grade(case):
    """Return (passed, reasons) for one case."""
    expect = case["expect"]
    try:
        result = extract_invoice(case["text"], claude)
    except InvoiceError as exc:
        if "error" in expect and expect["error"] in str(exc):
            return True, []
        if "error" in expect:
            return False, [f"InvoiceError {str(exc)!r} does not contain {expect['error']!r}"]
        return False, [f"unexpected InvoiceError: {exc}"]
    except Exception as exc:  # the model call failed or the seam crashed
        return False, [f"{type(exc).__name__}: {exc}"]

    if "error" in expect:
        return False, [f"expected InvoiceError, got a record with status {result['status']!r}"]
    problems = check(expect, result)
    return not problems, problems


def main():
    passed = 0
    for case in CASES:
        ok, reasons = grade(case)
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}")
        for reason in reasons:
            print(f"    {reason}")
    score = passed / len(CASES)
    print(f"passed {passed} of {len(CASES)}; target {TARGET:.2f}; model spend ${spent_usd:.4f}")
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
