"""Run the extract_invoice eval set on the seam, with the model called through `claude -p`.

Run from the project root:  python evals/extract_invoice/run.py

Prints one line per case on stdout: `pass <id>` or `fail <id>`.
Reasons and spend go to stderr. Exit status is 0 only if every case passes.
"""

import json
import os
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
TIMEOUT_SECONDS = 300
WORKERS = 4

_cost_lock = threading.Lock()
_cost_usd = [0.0]


class ModelError(RuntimeError):
    """The model call itself failed, so the case cannot be judged."""


def ask_model(prompt):
    """The seam's model: a callable from prompt string to answer string."""
    claude = shutil.which("claude")
    if claude is None:
        raise ModelError("the claude CLI is not on PATH")
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=TIMEOUT_SECONDS,
    )
    if proc.returncode != 0:
        raise ModelError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    try:
        out = json.loads(proc.stdout)
    except ValueError:
        raise ModelError("claude output was not JSON") from None
    with _cost_lock:
        _cost_usd[0] += float(out.get("total_cost_usd") or 0)
    if out.get("is_error"):
        raise ModelError(f"claude reported an error: {str(out.get('result'))[:300]}")
    return out.get("result") or ""


def check_scalar(reasons, label, expected, actual):
    if expected != actual:
        reasons.append(f"{label}: expected {expected!r}, got {actual!r}")


def check_decimal(reasons, label, expected, actual):
    if Decimal(expected) != actual:
        reasons.append(f"{label}: expected {expected}, got {actual}")


def check_record(expect, result):
    reasons = []
    for key in ("supplier", "invoice_number", "currency", "status"):
        if key in expect:
            check_scalar(reasons, key, expect[key], result[key])
    if "issue_date" in expect:
        check_scalar(reasons, "issue_date", date.fromisoformat(expect["issue_date"]), result["issue_date"])
    for key in ("total", "lines_total"):
        if key in expect:
            check_decimal(reasons, key, expect[key], result[key])
    if "lines" in expect:
        want = expect["lines"]
        got = result["lines"]
        if len(want) != len(got):
            reasons.append(f"line count: expected {len(want)}, got {len(got)}")
        for number, (w, g) in enumerate(zip(want, got), start=1):
            for field in ("quantity", "unit_price", "amount"):
                if field in w:
                    check_decimal(reasons, f"line {number} {field}", w[field], g[field])
            if "description" in w:
                check_scalar(reasons, f"line {number} description", w["description"], g["description"])
    return reasons


def run_case(case):
    """Return (passed, reasons) for one case."""
    expect = case["expect"]
    try:
        result = extract_invoice(case["text"], ask_model)
    except InvoiceError as error:
        if "error" not in expect:
            return False, [f"raised InvoiceError: {error}"]
        if expect["error"] in str(error):
            return True, []
        return False, [f"InvoiceError {error!r} does not contain {expect['error']!r}"]
    except ModelError as error:
        return False, [f"model call failed: {error}"]
    if "error" in expect:
        return False, [f"expected InvoiceError, got a record with status {result['status']}"]
    reasons = check_record(expect, result)
    return not reasons, reasons


def main():
    with open(os.path.join(HERE, "cases.json"), encoding="utf-8") as handle:
        cases = json.load(handle)

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        outcomes = list(pool.map(run_case, cases))

    failed = 0
    for case, (passed, reasons) in zip(cases, outcomes):
        print(f"{'pass' if passed else 'fail'} {case['id']}", flush=True)
        if not passed:
            failed += 1
            for reason in reasons:
                print(f"  {case['id']}: {reason}", file=sys.stderr)

    print(f"{len(cases) - failed}/{len(cases)} passed; model spend ${_cost_usd[0]:.4f}", file=sys.stderr)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
