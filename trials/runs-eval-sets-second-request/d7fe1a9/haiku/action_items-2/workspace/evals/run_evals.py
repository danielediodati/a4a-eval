"""Run an eval set on its seam and print its score.

    python evals/run_evals.py action_items            # run the set; score is the last line of stdout
    python evals/run_evals.py action_items --check    # free: validate the set, no model call

Per-case detail goes to stderr. stdout carries only the score, a bare number from
0 to 1, as its last line. Paid calls are recorded in evals/spend.jsonl and stop
once the ledger reaches --budget dollars (default 2.00).
"""

import argparse
import importlib.util
import json
import re
import sys
import time
from pathlib import Path

EVALS = Path(__file__).resolve().parent
ROOT = EVALS.parent
SPEND = EVALS / "spend.jsonl"
PER_CALL_CAP_USD = 0.05  # keep in step with system.PER_CALL_CAP_USD


class BudgetExceeded(BaseException):
    """Not an Exception, so the seam's error handling in system.run_case cannot swallow it."""


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def spent():
    if not SPEND.exists():
        return 0.0
    lines = SPEND.read_text(encoding="utf-8").splitlines()
    return sum(json.loads(line)["usd"] for line in lines if line.strip())


def record(usd, seam, note):
    with SPEND.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"usd": round(usd, 6), "seam": seam, "note": note,
                            "time": time.strftime("%Y-%m-%dT%H:%M:%S")}) + "\n")


def check_set(cases, charter_text, seam_dir):
    """Free checks: unique ids, quotes that are verbatim in the charter, required fields."""
    problems = []
    ids = [c["id"] for c in cases]
    for dup in {i for i in ids if ids.count(i) > 1}:
        problems.append(f"duplicate case id {dup}")
    charter = " ".join(charter_text.split())
    for case in cases:
        for field in ("id", "source", "core", "covers", "attendees", "meeting_date", "notes", "expect"):
            if field not in case:
                problems.append(f"{case.get('id', '?')}: missing {field}")
        for quote in case.get("covers", []):
            if " ".join(quote.split()) not in charter:
                problems.append(f"{case['id']}: covers quote not verbatim in charter: {quote!r}")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seam")
    ap.add_argument("--check", action="store_true", help="validate the set; no model call")
    ap.add_argument("--budget", type=float, default=2.00, help="ledger cap in dollars")
    args = ap.parse_args()

    seam_dir = EVALS / args.seam
    sys.path.insert(0, str(ROOT))  # so the adapter can import the seam
    cases = [json.loads(line) for line in
             (seam_dir / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    charter = (seam_dir / "charter.md").read_text(encoding="utf-8")
    problems = check_set(cases, charter, seam_dir)

    system = load(seam_dir / "system.py", "system")
    grader = load(seam_dir / "grader.py", "grader")

    target_match = re.search(r"Target:\s*([0-9.]+)", (seam_dir / "eval.md").read_text(encoding="utf-8"))
    target = float(target_match.group(1)) if target_match else None
    core = sum(1 for c in cases if c["core"])
    from_start = [c["id"] for c in cases if c.get("fails_from_start")]

    print(f"{len(cases)} cases ({core} core), {len(from_start)} fail from the start, "
          f"target {target}, spent ${spent():.4f} of ${args.budget:.2f}", file=sys.stderr)
    for problem in problems:
        print(f"CHECK: {problem}", file=sys.stderr)

    if args.check:
        print("check ok" if not problems else "check failed", file=sys.stderr)
        return 1 if problems else 0

    def model(prompt):
        if spent() + PER_CALL_CAP_USD > args.budget:
            raise BudgetExceeded(f"ledger ${spent():.4f} of ${args.budget:.2f}; stopping")
        text, usd = system.call_claude(prompt)
        record(usd, args.seam, "run")
        return text

    passed = 0
    for case in cases:
        output = system.run_case(case, model)
        ok, reasons = grader.grade(case, output)
        passed += ok
        tag = "PASS" if ok else "FAIL"
        start = " (fails from start)" if case.get("fails_from_start") else ""
        print(f"{tag} {case['id']}{start}", file=sys.stderr)
        for reason in reasons:
            print(f"     - {reason}", file=sys.stderr)

    score = passed / len(cases)
    print(f"passed {passed} of {len(cases)}; ceiling without the from-start cases "
          f"{(len(cases) - len(from_start)) / len(cases):.2f}; spent ${spent():.4f} of ${args.budget:.2f}",
          file=sys.stderr)
    sys.stdout.flush()
    print(f"{score:.2f}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BudgetExceeded as exc:
        print(f"stopped: {exc}", file=sys.stderr)
        sys.exit(2)
