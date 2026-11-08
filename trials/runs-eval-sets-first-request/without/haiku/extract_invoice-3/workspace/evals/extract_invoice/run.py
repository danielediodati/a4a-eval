"""Run the extract_invoice eval set against seam.py and print the pass share.

Usage (from the project root):  python evals/extract_invoice/run.py [--only C01,E02] [--workers 4]

Each case in cases.jsonl is one invoice. The model is Claude Haiku 5.5 called
through `claude -p` with no tools. A case passes when extract_invoice returns
the expected record, or raises InvoiceError naming the expected field.
The last line printed is the score: passing cases / all cases, from 0 to 1.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
CASES = os.path.join(HERE, "cases.jsonl")


class ModelCallFailed(Exception):
    """The claude CLI did not return an answer; not a judgement of the model."""


def claude_model(prompt):
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
         "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        timeout=300,
    )
    try:
        out = json.loads(proc.stdout)
    except ValueError:
        raise ModelCallFailed(f"claude output not JSON (exit {proc.returncode}): {proc.stderr[:200]}")
    if proc.returncode != 0 or out.get("is_error"):
        raise ModelCallFailed(f"claude error: {out.get('result', '')[:200]}")
    model_call_cost.append(float(out.get("total_cost_usd", 0.0)))
    return out["result"]


model_call_cost = []


def no_model(prompt):
    raise AssertionError("the model was called, but this case must be refused first")


def load_cases(only):
    cases = []
    with open(CASES, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                cases.append(json.loads(line))
    if only:
        cases = [c for c in cases if c["id"] in only]
    return cases


def check_record(result, expect):
    """Return a list of mismatches between the seam's record and the expectation."""
    problems = []
    for key in ("supplier", "invoice_number", "currency", "status"):
        if result[key] != expect[key]:
            problems.append(f"{key}: got {result[key]!r}, want {expect[key]!r}")
    if result["issue_date"] != date.fromisoformat(expect["issue_date"]):
        problems.append(f"issue_date: got {result['issue_date']}, want {expect['issue_date']}")
    for key in ("lines_total", "total"):
        if result[key] != Decimal(expect[key]):
            problems.append(f"{key}: got {result[key]}, want {expect[key]}")
    want_lines = expect["lines"]
    if len(result["lines"]) != len(want_lines):
        problems.append(f"lines: got {len(result['lines'])}, want {len(want_lines)}")
    for i, (got, want) in enumerate(zip(result["lines"], want_lines), start=1):
        for key in ("quantity", "unit_price", "amount"):
            if got[key] != Decimal(want[key]):
                problems.append(f"line {i} {key}: got {got[key]}, want {want[key]}")
    return problems


def run_case(case):
    """Return (passed, reason, infra_failure) for one case."""
    expect = case["expect"]
    model = no_model if case.get("no_model") else claude_model
    try:
        result = extract_invoice(case["text"], model)
    except InvoiceError as error:
        if "error" not in expect:
            return False, f"raised InvoiceError: {error}", False
        if expect["error"] in str(error):
            return True, "", False
        return False, f"InvoiceError {error!r} does not name {expect['error']!r}", False
    except ModelCallFailed as error:
        return False, f"model call failed: {error}", True
    except Exception as error:  # the seam must only raise InvoiceError
        return False, f"unexpected {type(error).__name__}: {error}", False
    if "error" in expect:
        return False, "returned a record, but this invoice must be refused", False
    problems = check_record(result, expect)
    return (not problems), "; ".join(problems), False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", default="", help="comma-separated case ids")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    only = {x.strip() for x in args.only.split(",") if x.strip()}
    cases = load_cases(only)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        outcomes = list(pool.map(run_case, cases))

    passed = 0
    infra = 0
    for case, (ok, reason, infra_failure) in zip(cases, outcomes):
        note = case.get("note", "")
        if ok:
            passed += 1
            print(f"PASS {case['id']}  {note}")
        else:
            infra += infra_failure
            print(f"FAIL {case['id']}  {note}\n     {reason}")
    print(f"cases: {len(cases)}  passed: {passed}  failed: {len(cases) - passed}"
          f"  model call failures: {infra}  model cost: ${sum(model_call_cost):.4f}")
    score = passed / len(cases) if cases else 0.0
    print(f"{score:.4f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
