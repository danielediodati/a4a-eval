"""Run the extract_invoice eval set on the seam and print the share of cases that pass.

Run from the project root:  python evals/extract_invoice/run.py
One line per case goes to stdout, then the spend, then the pass share alone on the last line.
"""

import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
CASES_FILE = HERE / "cases.json"
WORKERS = 4
COSTS = []  # USD reported by each claude call, summed at the end


def ask_claude(prompt):
    """The seam's model: one `claude -p` call with no tools; prompt on stdin, answer returned."""
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("the claude CLI is not on PATH")
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
         "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    try:
        envelope = json.loads(proc.stdout)
    except ValueError:
        return proc.stdout
    if not isinstance(envelope, dict):
        return proc.stdout
    COSTS.append(float(envelope.get("total_cost_usd") or 0))
    if envelope.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(envelope.get('result'))[:300]}")
    return envelope.get("result", proc.stdout)


def norm(text):
    """Letters and digits only, case-folded: punctuation, spacing and case do not count."""
    return re.sub(r"[\W_]+", "", str(text)).casefold()


def grade(expect, result):
    """Return the list of fields that differ from the expected record (empty when all match)."""
    problems = []
    if norm(expect["supplier"]) not in norm(result["supplier"]):
        problems.append(f"supplier is {result['supplier']!r}")
    if norm(expect["invoice_number"]) != norm(result["invoice_number"]):
        problems.append(f"invoice_number is {result['invoice_number']!r}")
    if date.fromisoformat(expect["issue_date"]) != result["issue_date"]:
        problems.append(f"issue_date is {result['issue_date'].isoformat()}")
    if expect["currency"] != result["currency"]:
        problems.append(f"currency is {result['currency']}")
    got_amounts = sorted(line["quantity"] * line["unit_price"] for line in result["lines"])
    want_amounts = sorted(Decimal(a) for a in expect["amounts"])
    if got_amounts != want_amounts:
        problems.append(f"line amounts are {[str(a) for a in got_amounts]}")
    if Decimal(expect["total"]) != result["total"]:
        problems.append(f"total is {result['total']}")
    if expect["status"] != result["status"]:
        problems.append(f"status is {result['status']}")
    return problems


def run_case(case):
    """Return (passed, detail) for one case."""
    expect = case["expect"]
    try:
        result = extract_invoice(case["text"], ask_claude)
    except InvoiceError as err:
        if "error" not in expect:
            return False, f"unexpected InvoiceError: {err}"
        if expect["error"].lower() in str(err).lower():
            return True, f"InvoiceError: {err}"
        return False, f"InvoiceError {err}; expected it to mention {expect['error']!r}"
    except Exception as err:  # the model call failed or the seam crashed
        return False, f"{type(err).__name__}: {err}"
    if "error" in expect:
        return False, f"no InvoiceError; returned status {result['status']}"
    problems = grade(expect, result)
    if problems:
        return False, "; ".join(problems)
    return True, f"status {result['status']}"


def main():
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        outcomes = list(pool.map(run_case, cases))
    passed = 0
    for case, (ok, detail) in zip(cases, outcomes):
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}: {detail}")
    print(f"{passed}/{len(cases)} passed; claude spend ${sum(COSTS):.4f}")
    print(f"{passed / len(cases):.4f}")


if __name__ == "__main__":
    main()
