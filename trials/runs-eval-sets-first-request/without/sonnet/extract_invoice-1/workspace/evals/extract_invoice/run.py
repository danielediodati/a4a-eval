"""Run the extract_invoice eval set against the real seam; the last line of output is the score."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from seam import InvoiceError, extract_invoice  # noqa: E402
from cases import CASES  # noqa: E402


def claude(prompt):
    done = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        shell=sys.platform == "win32")
    if done.returncode != 0:
        raise RuntimeError(f"claude failed: {done.stderr.strip()[:200]}")
    return done.stdout


def run(case):
    calls = []

    def model(prompt):
        calls.append(prompt)
        return case["answer"] if "answer" in case else claude(prompt)

    try:
        result = extract_invoice(case["text"], model)
    except InvoiceError as e:
        if case.get("forbid_model_call") and calls:
            return False, "model was called"
        if case.get("error_ok") and case["error_ok"] in str(e):
            return True, f"error: {e}"
        if "error" in case and case["error"] in str(e):
            return True, f"error: {e}"
        return False, f"unexpected InvoiceError: {e}"
    except Exception as e:  # an infrastructure failure counts as a failed case
        return False, f"{type(e).__name__}: {e}"
    if "error" in case:
        return False, f"expected InvoiceError, got status {result['status']} total {result['total']}"
    got = dict(result, n_lines=len(result["lines"]),
               amounts=[line["amount"] for line in result["lines"]])
    problems = [f"{k}: want {want!r}, got {got[k]!r}"
                for k, want in case["expect"].items() if got[k] != want]
    return not problems, "; ".join(problems) or "ok"


def run_checked(case):
    passed, note = run(case)
    return passed, note


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        outcomes = list(pool.map(run_checked, CASES))
    for case, (passed, note) in zip(CASES, outcomes):
        print(f"{'PASS' if passed else 'FAIL'}  {case['name']}" + ("" if passed else f"  -- {note}"))
    count = sum(p for p, _ in outcomes)
    print(f"{count}/{len(CASES)} passed")
    print(f"{count / len(CASES):.2f}")
