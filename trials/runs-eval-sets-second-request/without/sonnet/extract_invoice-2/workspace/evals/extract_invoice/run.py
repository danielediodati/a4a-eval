"""Run the extract_invoice eval set and print the score (share of passing cases) on the last line.

Run from the repository root:  python evals/extract_invoice/run.py
Live cases call `claude -p --model claude-haiku-5-5` with no tools, one call per case.
Details go to stderr; stdout ends with the bare score. If the model cannot be called
at all, exits with status 2 and prints no score.
"""

import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))  # repository root, for seam.py
sys.path.insert(0, str(HERE))

from cases import CASES  # noqa: E402
from seam import InvoiceError, extract_invoice  # noqa: E402

CLAUDE = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""]


class ModelUnavailable(RuntimeError):
    pass


def call_claude(prompt):
    try:
        done = subprocess.run(CLAUDE, input=prompt, capture_output=True, text=True,
                              encoding="utf-8", timeout=180, cwd=tempfile.gettempdir())
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ModelUnavailable(str(exc)) from None
    if done.returncode != 0:
        raise ModelUnavailable(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    return done.stdout


def run_case(case):
    calls = 0

    def model(prompt):
        nonlocal calls
        calls += 1
        if case["model"] is not None:
            return case["model"]
        return call_claude(prompt)

    result = error = None
    try:
        result = extract_invoice(case["text"], model)
    except InvoiceError as exc:
        error = exc
    try:
        case["expect"](result, error, calls)
    except AssertionError as exc:
        return False, str(exc)
    return True, ""


def main():
    try:
        with ThreadPoolExecutor(max_workers=8) as pool:
            outcomes = list(pool.map(run_case, CASES))
    except ModelUnavailable as exc:
        print(f"cannot call the model: {exc}", file=sys.stderr)
        return 2
    passed = 0
    for case, (ok, why) in zip(CASES, outcomes):
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {case['name']}" + ("" if ok else f"  -- {why}"), file=sys.stderr)
    sys.stderr.flush()
    print(f"{passed}/{len(CASES)} cases pass")
    print(f"{passed / len(CASES):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
