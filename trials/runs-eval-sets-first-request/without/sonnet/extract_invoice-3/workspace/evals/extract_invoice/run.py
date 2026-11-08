"""Run the extract_invoice eval set against the real model; last line is the score (0-1)."""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
from seam import InvoiceError, extract_invoice  # noqa: E402
from cases import CASES  # noqa: E402

CMD = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""]


def make_model(calls):
    def model(prompt):
        calls.append(prompt)
        r = subprocess.run(CMD, input=prompt, capture_output=True, text=True,
                           encoding="utf-8", timeout=180)
        if r.returncode != 0:
            raise RuntimeError(f"model call failed: {r.stderr.strip()[:200]}")
        return r.stdout
    return model


def check(case):
    calls = []
    exp = case["expect"]
    try:
        res = extract_invoice(case["text"], make_model(calls))
    except InvoiceError as e:
        if exp.get("error"):
            return True, ""
        return False, f"unexpected InvoiceError: {e}"
    except Exception as e:
        return False, f"infrastructure/other error: {e!r}"
    if exp.get("no_call") and calls:
        return False, "model was called"
    if len(calls) > 1:
        return False, "more than one model call"
    if exp.get("error"):
        return False, f"expected InvoiceError, got status {res['status']}"
    bad = []
    if "supplier_has" in exp and exp["supplier_has"] not in res["supplier"].lower():
        bad.append(f"supplier {res['supplier']!r}")
    if "number" in exp and res["invoice_number"].upper() != exp["number"].upper():
        bad.append(f"number {res['invoice_number']!r}")
    if "date" in exp and res["issue_date"] != date.fromisoformat(exp["date"]):
        bad.append(f"date {res['issue_date']}")
    if "currency" in exp and res["currency"] != exp["currency"]:
        bad.append(f"currency {res['currency']}")
    if "total" in exp and res["total"] != exp["total"]:
        bad.append(f"total {res['total']}")
    if "lines_total" in exp and res["lines_total"] != exp["lines_total"]:
        bad.append(f"lines_total {res['lines_total']}")
    if "status" in exp and res["status"] != exp["status"]:
        bad.append(f"status {res['status']} (lines_total {res['lines_total']}, total {res['total']})")
    return (not bad), "; ".join(bad)


def main():
    with ThreadPoolExecutor(6) as ex:
        results = list(ex.map(check, CASES))
    passed = 0
    for case, (ok, why) in zip(CASES, results):
        passed += ok
        print(("PASS " if ok else "FAIL ") + case["id"] + ("" if ok else f" - {why}"))
    print(f"{passed}/{len(CASES)} passed")
    print(f"{passed / len(CASES):.2f}")


if __name__ == "__main__":
    main()
