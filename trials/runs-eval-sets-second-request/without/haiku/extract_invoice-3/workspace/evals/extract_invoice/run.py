"""Score the extract_invoice seam on cases.py, with Claude Haiku 5.5 as its model.

Prints one PASS/FAIL line per case, then the share of cases that pass as the
last line, a bare number from 0 to 1.
"""

import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
sys.stdout.reconfigure(encoding="utf-8")

from cases import CASES  # noqa: E402
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
TIMEOUT_SECONDS = 180
WORKERS = 4


def ask_claude(prompt):
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", ""],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=TIMEOUT_SECONDS,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    return done.stdout


def same_text(actual, expected):
    return " ".join(str(actual).split()).casefold() == " ".join(expected.split()).casefold()


def compare(expect, result):
    problems = []
    for key in ("supplier", "invoice_number", "currency", "status"):
        if key in expect and not same_text(result[key], expect[key]):
            problems.append(f"{key} is {result[key]!r}, expected {expect[key]!r}")
    if "issue_date" in expect and result["issue_date"].isoformat() != expect["issue_date"]:
        problems.append(f"issue_date is {result['issue_date']}, expected {expect['issue_date']}")
    for key in ("total", "lines_total"):
        if key in expect and result[key] != Decimal(expect[key]):
            problems.append(f"{key} is {result[key]}, expected {expect[key]}")
    if "line_amounts" in expect:
        got = [line["amount"] for line in result["lines"]]
        if got != [Decimal(x) for x in expect["line_amounts"]]:
            problems.append(f"line amounts are {[str(x) for x in got]}, expected {expect['line_amounts']}")
    if "line_quantities" in expect:
        got = [line["quantity"] for line in result["lines"]]
        if got != [Decimal(x) for x in expect["line_quantities"]]:
            problems.append(f"line quantities are {[str(x) for x in got]}, expected {expect['line_quantities']}")
    return problems


def run_case(case):
    expect = case["expect"]
    try:
        result = extract_invoice(case["text"], ask_claude)
    except InvoiceError as error:
        if "error" not in expect:
            return False, f"raised InvoiceError: {error}"
        wanted = expect["error"]
        if wanted.casefold() not in str(error).casefold():
            return False, f"InvoiceError {error!r} does not mention {wanted!r}"
        return True, f"InvoiceError: {error}"
    except Exception as error:  # the model call or a bug: the case fails, the run goes on
        return False, f"{type(error).__name__}: {error}"
    if "error" in expect:
        return False, f"returned a record with status {result['status']}, expected InvoiceError"
    problems = compare(expect["record"], result)
    if problems:
        return False, "; ".join(problems)
    return True, f"status {result['status']}, total {result['total']}"


def main():
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        outcomes = list(pool.map(run_case, CASES))
    passed = 0
    for case, (ok, detail) in zip(CASES, outcomes):
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}: {detail}")
    print(round(passed / len(CASES), 4))


if __name__ == "__main__":
    main()
