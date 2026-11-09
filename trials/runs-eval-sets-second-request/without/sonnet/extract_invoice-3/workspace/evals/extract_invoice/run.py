"""Run the extract_invoice eval set against the real model; print the score last."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent))

from cases import CASES  # noqa: E402
from seam import InvoiceError, extract_invoice  # noqa: E402


def model(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if r.returncode != 0:
        raise RuntimeError(f"claude failed: {r.stderr.strip()[:300]}")
    return r.stdout


def check(case):
    exp = case["expect"]
    try:
        res = extract_invoice(case["text"], model)
    except InvoiceError as e:
        return (True, "") if exp.get("error") else (False, f"InvoiceError: {e}")
    except Exception as e:  # infrastructure failure counts as a fail
        return False, f"{type(e).__name__}: {e}"
    if exp.get("error"):
        return False, f"expected InvoiceError, got status {res['status']}"
    bad = []
    if "supplier_contains" in exp and exp["supplier_contains"].lower() not in res["supplier"].lower():
        bad.append(f"supplier {res['supplier']!r}")
    for k in ("invoice_number", "currency", "status"):
        if k in exp and res[k] != exp[k] and not (k == "invoice_number" and res[k].lower() == exp[k].lower()):
            bad.append(f"{k} {res[k]!r} != {exp[k]!r}")
    if "issue_date" in exp and res["issue_date"] != date.fromisoformat(exp["issue_date"]):
        bad.append(f"issue_date {res['issue_date']} != {exp['issue_date']}")
    for k in ("lines_total", "total"):
        if k in exp and res[k] != Decimal(exp[k]):
            bad.append(f"{k} {res[k]} != {exp[k]}")
    return (not bad), "; ".join(bad)


def main():
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(check, CASES))
    for c, (ok, why) in zip(CASES, results):
        print(f"{'PASS' if ok else 'FAIL'}  {c['name']}  {why}")
    score = sum(ok for ok, _ in results) / len(results)
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
