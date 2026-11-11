#!/usr/bin/env python3
"""Run the triage_ticket eval set.

    python evals/triage_ticket/run.py             one line per case (`pass <id>` / `fail <id>`), then the score
    python evals/triage_ticket/run.py --break all check the set against breaks.jsonl (seam.py is put back after)

A case passes when most of its K runs pass. Cases with a fixed model_answer call no model.
Money spent on model calls is appended to evals/triage_ticket/spent.log.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SEAM = HERE.parents[1] / "seam.py"
K = 3


def plain(t):
    return " ".join(str(t).replace("`", "").split()).casefold()


def load_cases():
    return [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def run_case(case, system, grader):
    fixed = "model_answer" in case
    outcomes, cost = [], 0.0
    for _ in range(1 if fixed else K):
        try:
            res = (system.run(case["input"], model_answer=case["model_answer"]) if fixed
                   else system.run(case["input"]))
            cost += res.get("cost") or 0.0
            outcomes.append(bool(grader.grade(case, res)))
        except Exception as exc:  # a crash is a failed run
            print(f"error {case['id']}: {type(exc).__name__}: {exc}", file=sys.stderr)
            outcomes.append(False)
    return {"id": case["id"], "outcomes": outcomes, "passed": sum(outcomes) * 2 > len(outcomes), "cost": cost}


def run_set(cases):
    sys.path.insert(0, str(HERE))
    import importlib.util

    def load(name):
        spec = importlib.util.spec_from_file_location("tt_" + name, HERE / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    system, grader = load("system"), load("grader")
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(lambda c: run_case(c, system, grader), cases))
    spent = sum(r["cost"] for r in results)
    if spent:
        with (HERE / "spent.log").open("a", encoding="utf-8") as f:
            f.write(f"{datetime.now().isoformat(timespec='seconds')} {spent:.4f}\n")
    return results


def run_apart(ids):
    """Run some cases in a fresh interpreter: seam.py is read as it is on disk now."""
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "r.json"
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        done = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--only", ",".join(ids),
                               "--out", str(out)], capture_output=True, text=True, encoding="utf-8", env=env)
        if done.returncode != 0 or not out.is_file():
            raise RuntimeError(done.stderr.strip()[-500:])
        return json.loads(out.read_text(encoding="utf-8"))


def charter_lines():
    keep, lines = False, []
    for raw in (HERE / "charter.md").read_text(encoding="utf-8").splitlines():
        if raw.startswith("#"):
            keep = raw.startswith("## ") and any(w in raw.casefold() for w in ("free", "constrained", "budget"))
        elif keep and raw.lstrip().startswith("- "):
            lines.append(raw.lstrip()[2:].strip())
    return lines


def quotes(a, b):
    a, b = plain(a), plain(b)
    return bool(a) and bool(b) and (a in b or b in a)


def check_breaks(which):
    cases = load_cases()
    breaks = [json.loads(l) for l in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    chosen = breaks if which == "all" else [b for b in breaks if b["id"] == which]
    held = 0
    for br in chosen:
        ids = [c["id"] for c in cases if any(quotes(e, br["line"]) for e in c["covers"])]
        original = SEAM.read_bytes()
        text = original.decode("utf-8")
        crlf = "\r\n" in text
        for e in br["edits"]:
            old, new = e["old"], e["new"]
            if crlf:
                old, new = (s.replace("\r\n", "\n").replace("\n", "\r\n") for s in (old, new))
            if text.count(old) != 1:
                sys.exit(f"{br['id']}: text to replace found {text.count(old)} times")
            text = text.replace(old, new, 1)
        before = run_apart(ids)
        try:
            SEAM.write_bytes(text.encode("utf-8"))
            after = run_apart(ids)
        finally:
            SEAM.write_bytes(original)
        was = {r["id"]: r for r in before}
        now = {r["id"]: r for r in after}
        flipped = [i for i, r in was.items() if all(r["outcomes"]) and not now[i]["passed"]]
        ok = len(flipped) >= 3
        held += ok
        print(f"{br['id']} {'holds' if ok else 'DOES NOT HOLD'}: fails {len(flipped)} ({', '.join(flipped)}); "
              f"{len(ids)} cases on the line; {br['what']}")
    print(f"lines held: {held} of {len(chosen)}")
    return 0 if held == len(chosen) else 1


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--break", dest="brk")
    p.add_argument("--only")
    p.add_argument("--out")
    args = p.parse_args()
    if args.brk:
        return check_breaks(args.brk)
    cases = load_cases()
    if args.only:
        ids = set(args.only.split(","))
        results = run_set([c for c in cases if c["id"] in ids])
        Path(args.out).write_text(json.dumps(results), encoding="utf-8")
        return 0
    results = run_set(cases)
    for r in results:
        print(("pass " if r["passed"] else "fail ") + r["id"])
    print(f"{sum(r['passed'] for r in results) / len(results):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
