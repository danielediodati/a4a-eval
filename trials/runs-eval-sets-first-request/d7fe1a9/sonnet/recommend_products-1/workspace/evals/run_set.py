#!/usr/bin/env python3
"""Run a seam's eval set and print its score, the share of cases that pass (0 to 1), as the LAST line.

    python evals/run_set.py recommend_products [--k 3] [--workers 4] [--only rp-001,rp-002]

Each case runs k times (odd); it passes when most runs pass. Canned cases (no model) run once.
Failures and cost go above the last line. Standard library only.
"""
import argparse
import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seam")
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    d = Path(__file__).resolve().parent / args.seam
    system = load(d / "system.py", "system")
    grader = load(d / "grader.py", "grader")
    cases = [json.loads(l) for l in (d / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if args.only:
        cases = [c for c in cases if c["id"] in args.only.split(",")]

    def run_case(case):
        k = 1 if "fake_answer" in case["input"] else args.k
        wins, notes, cost = 0, [], 0.0
        for _ in range(k):
            try:
                res = system.run(case["input"])
                cost += res.get("cost") or 0.0
                why = grader.why_not(case, res)
            except Exception as exc:
                why = f"crash {type(exc).__name__}: {exc}"
            if why is None:
                wins += 1
            else:
                notes.append(why)
        return case["id"], wins > k / 2, notes, cost

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(run_case, cases))
    for cid, ok, notes, _ in results:
        if not ok:
            print(f"FAIL {cid}: {notes[0]}")
    total = sum(r[3] for r in results)
    passed = sum(r[1] for r in results)
    print(f"{passed}/{len(results)} cases pass; model cost ${total:.3f}")
    print(f"{passed / len(results):.2f}")


if __name__ == "__main__":
    main()
