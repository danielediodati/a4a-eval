"""Runs an eval set on its seam. Standard library only.

    python evals/run.py extract_invoice            one line per case on stdout: `pass <id>` or `fail <id>`
    python evals/run.py extract_invoice --break all   does the set catch each break of breaks.jsonl?

A case runs k times (default 3) and passes on the majority. Everything else (per-behaviour scores against
the bars of eval.md, cost, the budget) goes to stderr. Spending is kept in evals/spending.json and a run
that would pass the budget refuses to start.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
BUDGET = 2.00


def load(seam):
    d = ROOT / seam
    sys.path.insert(0, str(d))
    import importlib.util
    mods = []
    for name in ("system", "grader"):
        spec = importlib.util.spec_from_file_location(f"{seam}_{name}", d / f"{name}.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        mods.append(m)
    cases = [json.loads(l) for l in (d / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    return d, mods[0], mods[1], cases


def run_case(case, system, grader, k):
    wins, cost, errors = 0, 0.0, []
    for _ in range(k):
        try:
            res = system.run(case["input"])
            cost += res.get("cost") or 0.0
            wins += bool(grader.grade(case, res))
        except Exception as exc:  # a crash is a failed run
            cost += system.COST_PER_CASE
            errors.append(f"{type(exc).__name__}: {exc}")
    return {"id": case["id"], "passed": wins > k / 2, "cost": cost, "errors": errors}


def run_all(cases, system, grader, k, workers=6):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(lambda c: run_case(c, system, grader, k), cases))


def spending():
    p = ROOT / "spending.json"
    return json.loads(p.read_text()) if p.exists() else {"budget": BUDGET, "spent": 0.0}


def spend(amount):
    s = spending()
    s["spent"] += amount
    (ROOT / "spending.json").write_text(json.dumps(s, indent=1))
    return s


def sign_p(losses, gains):
    n = losses + gains
    return sum(math.comb(n, i) for i in range(losses, n + 1)) / 2 ** n if n else 1.0


def bars(d):
    text = (d / "eval.md").read_text(encoding="utf-8") if (d / "eval.md").exists() else ""
    return [(float(m.group(1)), m.group(2).strip())
            for m in re.finditer(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)", text)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seam")
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--break", dest="brk")
    ap.add_argument("--only")  # internal: ids file, results file
    ap.add_argument("--out")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    d, system, grader, cases = load(a.seam)

    if a.only:  # one side of a break check, in a fresh process
        ids = set(json.loads(Path(a.only).read_text()))
        res = run_all([c for c in cases if c["id"] in ids], system, grader, a.k, a.workers)
        Path(a.out).write_text(json.dumps(res))
        return 0

    s = spending()
    est = system.COST_PER_CASE * a.k * len(cases)
    if a.brk is None and s["spent"] + est > s["budget"]:
        sys.exit(f"refused: about ${est:.2f} would pass the ${s['budget']:.2f} budget (spent ${s['spent']:.2f})")

    if a.brk is None:
        res = run_all(cases, system, grader, a.k, a.workers)
        (d / "last.json").write_text(json.dumps(res, indent=1))
        for r in res:
            print(("pass " if r["passed"] else "fail ") + r["id"])
        paid = sum(r["cost"] for r in res)
        s = spend(paid)
        by = {c["id"]: c for c in cases}
        print(f"cost ${paid:.3f}; spent ${s['spent']:.2f} of ${s['budget']:.2f}", file=sys.stderr)
        for r in res:
            for e in r["errors"][:1]:
                print(f"  {r['id']}: {e}", file=sys.stderr)
        for bar, line in bars(d):
            mine = [r for r in res if any(line.casefold() in x.casefold() or x.casefold() in line.casefold()
                                          for x in by[r["id"]]["covers"])]
            score = sum(r["passed"] for r in mine) / max(1, len(mine))
            flag = "" if score >= bar else "  <- below bar"
            print(f"  {score:.2f} (bar {bar:.2f}, {len(mine)} cases) {line[:60]}{flag}", file=sys.stderr)
        return 0

    # ---- breaks ----
    base = {r["id"]: r for r in json.loads((d / "last.json").read_text())}
    breaks = [json.loads(l) for l in (d / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if a.brk != "all":
        breaks = [b for b in breaks if b["id"] == a.brk]
    for b in breaks:
        ids = [c["id"] for c in cases if any(b["line"].casefold() in x.casefold() or x.casefold() in b["line"].casefold()
                                              for x in c["covers"])]
        files = {}
        for e in b["edits"]:
            p = PROJECT / e["file"]
            files.setdefault(p, p.read_bytes())
        try:
            for e in b["edits"]:
                p = PROJECT / e["file"]
                text = p.read_text(encoding="utf-8")
                assert text.count(e["old"]) == 1, f"{b['id']}: old text found {text.count(e['old'])} times"
                p.write_text(text.replace(e["old"], e["new"]), encoding="utf-8")
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "ids.json").write_text(json.dumps(ids))
                subprocess.run([sys.executable, "-B", __file__, a.seam, "--only", str(Path(tmp) / "ids.json"),
                                "--out", str(Path(tmp) / "out.json"), "--k", str(a.k)], check=True)
                after = {r["id"]: r for r in json.loads((Path(tmp) / "out.json").read_text())}
        finally:
            for p, data in files.items():
                p.write_bytes(data)
        spend(sum(r["cost"] for r in after.values()))
        losses = [i for i in ids if base[i]["passed"] and not after[i]["passed"]]
        gains = [i for i in ids if not base[i]["passed"] and after[i]["passed"]]
        passing = sum(base[i]["passed"] for i in ids)
        p = sign_p(len(losses), len(gains))
        status = "short" if passing < 5 else ("caught" if p < 0.05 else "missed")
        print(f"{b['id']} {status}: -{len(losses)}/+{len(gains)} p={p:.3f} ({passing}/{len(ids)} passing "
              f"unbroken) {b['what']}")
        if losses:
            print("   lost:", ", ".join(losses))
    print(f"spent ${spending()['spent']:.2f} of ${spending()['budget']:.2f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
