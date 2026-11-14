#!/usr/bin/env python3
"""Compact eval runner (standard library only).

    python evals/runner.py <seam>                run every case k times; print `pass <id>` / `fail <id>`, one per line
    python evals/runner.py <seam> --break all    check that the set catches each break of breaks.jsonl
    python evals/runner.py --agree-budget 2.00   record the spending budget the user agreed

Reads evals/<seam>/{cases.jsonl,eval.md,system.py,grader.py,breaks.jsonl}. A case passes when most of its
k runs pass. Everything but the case lines goes to stderr, with the per-behaviour scores against the bars.
Paid calls are added to evals/spending.json and refused past the budget.
"""
import argparse
import importlib.util
import json
import math
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SPENDING = ROOT / "spending.json"


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def spending():
    return json.loads(SPENDING.read_text()) if SPENDING.exists() else None


def run_case(case, system, grader, k):
    outs, cost = [], 0.0
    for _ in range(k):
        try:
            res = system.run(case["input"])
            cost += res.get("cost") or system.COST_PER_CASE
            outs.append(bool(grader.grade(case, res)))
        except Exception as exc:  # a crash is a failed run
            log(f"  {case['id']}: {type(exc).__name__}: {exc}")
            outs.append(False)
            cost += system.COST_PER_CASE
    return {"id": case["id"], "passed": sum(outs) > k / 2, "runs": outs, "cost": cost}


def run_cases(cases, system, grader, k, workers=4):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(lambda c: run_case(c, system, grader, k), cases))
    paid = sum(r["cost"] for r in results)
    sp = spending()
    if sp:
        sp["spent"] += paid
        SPENDING.write_text(json.dumps(sp, indent=1))
    return results


def guard(system, n_calls):
    sp = spending()
    est = n_calls * system.COST_PER_CASE
    if sp is None or sp["spent"] + est > sp["budget"]:
        sys.exit(f"refused: estimate ${est:.3f}, spending {sp}; agree a budget first")


def sign_test(wins, losses):
    n = wins + losses
    return 1.0 if n == 0 else sum(math.comb(n, i) for i in range(wins, n + 1)) / 2 ** n


def covered(line, case):
    return any(" ".join(e.split()).casefold() in " ".join(line.split()).casefold() or
               " ".join(line.split()).casefold() in " ".join(e.split()).casefold() for e in case["covers"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seam", nargs="?")
    ap.add_argument("--agree-budget", type=float)
    ap.add_argument("--break", dest="brk")
    ap.add_argument("--k", type=int, default=3)
    args = ap.parse_args()
    if args.agree_budget is not None:
        SPENDING.write_text(json.dumps({"budget": args.agree_budget, "spent": 0.0}, indent=1))
        return 0
    d = ROOT / args.seam
    system, grader = load(d / "system.py", "system"), load(d / "grader.py", "grader")
    cases = [json.loads(x) for x in (d / "cases.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    bars = [(float(m[1]), m[2].strip()) for m in
            re.finditer(r"(?m)^- Bar:\s*([\d.]+)\s*\|([^|\n]+)", (d / "eval.md").read_text(encoding="utf-8"))]
    k = args.k

    if args.brk:
        return check_breaks(d, system, grader, cases, k, args.brk)

    guard(system, len(cases) * k)
    results = run_cases(cases, system, grader, k)
    for r in results:  # the only thing on stdout
        print(("pass " if r["passed"] else "fail ") + r["id"])
    by_id = {r["id"]: r for r in results}
    for bar, line in bars:
        mine = [by_id[c["id"]] for c in cases if covered(line, c)]
        score = sum(r["passed"] for r in mine) / len(mine)
        log(f"{score:.2f} (bar {bar:.2f}) {line[:60]}{'  <- BELOW BAR' if score < bar else ''}")
    log(f"cost ${sum(r['cost'] for r in results):.4f}; spending {spending()}")
    return 0


def check_breaks(d, system, grader, cases, k, which):
    seam_file = system.SEAM
    breaks = [json.loads(x) for x in (d / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    if which != "all":
        breaks = [b for b in breaks if b["id"] == which]
    original = seam_file.read_bytes()
    for b in breaks:
        mine = [c for c in cases if covered(b["line"], c)]
        guard(system, 2 * len(mine) * k)
        before = run_cases(mine, system, grader, k)
        text = original.decode("utf-8")
        for e in b["edits"]:
            if text.count(e["old"]) != 1:
                sys.exit(f"{b['id']}: text to replace not found exactly once")
            text = text.replace(e["old"], e["new"], 1)
        try:
            seam_file.write_bytes(text.encode("utf-8"))
            after = run_cases(mine, system, grader, k)
        finally:
            seam_file.write_bytes(original)
        was = {r["id"]: r["passed"] for r in before}
        now = {r["id"]: r["passed"] for r in after}
        losses = [i for i in was if was[i] and not now[i]]
        gains = [i for i in was if not was[i] and now[i]]
        blind = [i for i in was if not was[i]]
        p = sign_test(len(losses), len(gains))
        passing = len(was) - len(blind)
        status = "short" if passing < 5 else ("caught" if p < 0.05 else "missed")
        print(f"{b['id']}: {status}: {len(losses)} pass->fail, {len(gains)} fail->pass, p={p:.3f}; "
              f"{passing}/{len(was)} passing on the seam as it is; blind: {blind}; lost: {losses}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
