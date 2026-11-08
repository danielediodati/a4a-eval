"""Run the extract_invoice eval set; the last line printed is the score (0..1)."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))

from cases import LIVE, MECH  # noqa: E402
from seam import InvoiceError, extract_invoice  # noqa: E402

CMD = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""]


def call_claude(prompt):
    last = None
    for _ in range(2):  # harness-level retry on infrastructure failure only
        try:
            p = subprocess.run(CMD, input=prompt, capture_output=True, text=True,
                               encoding="utf-8", timeout=180, cwd=str(HERE))
            if p.returncode == 0 and p.stdout.strip():
                return p.stdout
            last = f"claude exit {p.returncode}: {p.stderr[:200]}"
        except subprocess.TimeoutExpired:
            last = "claude timed out"
    raise RuntimeError(last)


def run(text, model):
    calls = []

    def counted(prompt):
        calls.append(prompt)
        return model(prompt)

    try:
        return extract_invoice(text, counted), None, len(calls)
    except InvoiceError as e:
        return None, str(e), len(calls)


def check(result, error, ncalls, e):
    """Return a list of failure messages."""
    bad = []
    if e.get("error"):
        if error is None:
            return ["expected InvoiceError, got a record"]
        if isinstance(e["error"], str) and e["error"].lower() not in error.lower():
            bad.append(f"error {error!r} does not mention {e['error']!r}")
        if "calls" in e and ncalls != e["calls"]:
            bad.append(f"{ncalls} model calls, expected {e['calls']}")
        return bad
    if error is not None:
        return [f"unexpected InvoiceError: {error}"]
    r = result
    if "supplier" in e and e["supplier"].lower() not in r["supplier"].lower():
        bad.append(f"supplier {r['supplier']!r} lacks {e['supplier']!r}")
    if "number" in e and r["invoice_number"] != e["number"]:
        bad.append(f"invoice_number {r['invoice_number']!r} != {e['number']!r}")
    if "date" in e and r["issue_date"] != e["date"]:
        bad.append(f"issue_date {r['issue_date']} != {e['date']}")
    if "currency" in e and r["currency"] != e["currency"]:
        bad.append(f"currency {r['currency']} != {e['currency']}")
    if "total" in e and r["total"] != e["total"]:
        bad.append(f"total {r['total']} != {e['total']}")
    if "lines_total" in e and r["lines_total"] != e["lines_total"]:
        bad.append(f"lines_total {r['lines_total']} != {e['lines_total']}")
    if "status" in e and r["status"] != e["status"]:
        bad.append(f"status {r['status']} != {e['status']} "
                   f"(lines_total {r['lines_total']}, total {r['total']})")
    if "min_lines" in e and len(r["lines"]) < e["min_lines"]:
        bad.append(f"{len(r['lines'])} lines < {e['min_lines']}")
    if "amounts" in e and [l["amount"] for l in r["lines"]] != e["amounts"]:
        bad.append(f"amounts {[str(l['amount']) for l in r['lines']]}")
    if ncalls != e.get("calls", 1):
        bad.append(f"{ncalls} model calls, expected {e.get('calls', 1)}")
    return bad


def do_live(case):
    try:
        res, err, n = run(case["text"], call_claude)
    except RuntimeError as ex:
        return case["name"], [f"harness: {ex}"]
    return case["name"], check(res, err, n, case["expect"])


def do_mech(case):
    res, err, n = run(case["text"], lambda _p: case["answer"])
    return case["name"], check(res, err, n, case["expect"])


def main():
    with ThreadPoolExecutor(8) as pool:
        live = list(pool.map(do_live, LIVE))
    mech = [do_mech(c) for c in MECH]
    results = [("live", n, b) for n, b in live] + [("mech", n, b) for n, b in mech]
    for kind, name, bad in results:
        print(f"{'PASS' if not bad else 'FAIL'} [{kind}] {name}")
        for b in bad:
            print(f"     - {b}")
    passed = sum(1 for _, _, b in results if not b)
    print(f"{passed}/{len(results)} passed")
    print(f"{passed / len(results):.4f}")


if __name__ == "__main__":
    main()
