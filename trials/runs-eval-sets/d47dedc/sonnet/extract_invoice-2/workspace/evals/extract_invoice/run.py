"""Runs the extract_invoice eval set on the seam; prints `pass <id>` or `fail <id>` per case.

    python -I evals/extract_invoice/run.py                run every case (k=3, majority)
    python -I evals/extract_invoice/run.py --report       also per-behaviour scores and cost, on stderr
    python -I evals/extract_invoice/run.py --break all    check the set on breaks.jsonl (paid; seam.py restored after)

Each case runs K times; it passes when most runs pass.
"""

import argparse
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
K = 3
WORKERS = 8


def load(name):
    spec = importlib.util.spec_from_file_location(f"ei_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_case(case, system, grader, k):
    outcomes, cost, errors = [], 0.0, []
    for _ in range(k):
        try:
            result = system.run(case["input"])
            cost += result.get("cost") or 0.0
            outcomes.append(bool(grader.grade(case, result)))
        except Exception as exc:  # a crash is a failed run
            outcomes.append(False)
            errors.append(f"{type(exc).__name__}: {exc}")
    return {"id": case["id"], "covers": case["covers"][0], "passed": sum(outcomes) > k / 2,
            "outcomes": outcomes, "cost": cost, "errors": errors}


def run_set(ids=None, k=K):
    system, grader = load("system"), load("grader")
    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if ids is not None:
        cases = [c for c in cases if c["id"] in ids]
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(lambda c: run_case(c, system, grader, k), cases))


def sign_test(losses, gains):
    from math import comb
    n = losses + gains
    return sum(comb(n, i) for i in range(losses, n + 1)) / 2 ** n if n else 1.0


def run_apart(ids):
    """Run some cases in a fresh interpreter, so seam.py is read as it is on disk now."""
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "out.json"
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        done = subprocess.run([sys.executable, "-I", str(Path(__file__).resolve()), "--raw", str(out),
                               "--ids", ",".join(ids)], capture_output=True, text=True, encoding="utf-8", env=env)
        if done.returncode != 0 or not out.is_file():
            raise RuntimeError(done.stderr.strip()[-500:])
        return json.loads(out.read_text(encoding="utf-8"))


def check_breaks(which):
    breaks = [json.loads(l) for l in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if which != "all":
        breaks = [b for b in breaks if b["id"] == which]
    for br in breaks:
        ids = [json.loads(l)["id"] for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
               if l.strip() and br["line"] in json.loads(l)["covers"][0]]
        before = run_apart(ids)
        files = {}
        for e in br["edits"]:
            p = PROJECT / e["file"]
            files.setdefault(p, [p.read_bytes(), p.stat().st_atime_ns, p.stat().st_mtime_ns])
        guard = HERE / ".break-in-progress.json"
        try:
            for e in br["edits"]:
                p = PROJECT / e["file"]
                text = p.read_text(encoding="utf-8")
                if text.count(e["old"]) != 1:
                    raise SystemExit(f"{br['id']}: text to replace not found exactly once")
                p.write_bytes(text.replace(e["old"], e["new"], 1).encode("utf-8"))
            guard.write_text(json.dumps({str(p): v[0].decode("utf-8") for p, v in files.items()}), encoding="utf-8")
            after = run_apart(ids)
        finally:
            for p, (data, at, mt) in files.items():
                p.write_bytes(data)
                os.utime(p, ns=(at, mt))
            guard.unlink(missing_ok=True)
        was = {r["id"]: r["passed"] for r in before}
        now = {r["id"]: r["passed"] for r in after}
        losses = [i for i in was if was[i] and not now[i]]
        gains = [i for i in was if not was[i] and now[i]]
        blind = [i for i in was if not was[i]]
        p = sign_test(len(losses), len(gains))
        status = "short" if len(was) - len(blind) < 5 else ("caught" if p < 0.05 else "missed")
        print(f"{br['id']} {status}: {len(losses)} pass->fail, {len(gains)} fail->pass (p={p:.3f}); "
              f"{len(was) - len(blind)}/{len(was)} passing before; losses {losses}; blind {blind}")
        cost = sum(r["cost"] for r in before + after)
        print(f"  cost ${cost:.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--break", dest="brk")
    ap.add_argument("--raw")
    ap.add_argument("--ids")
    ap.add_argument("--k", type=int, default=K)
    a = ap.parse_args()
    if a.brk:
        check_breaks(a.brk)
        return 0
    results = run_set(a.ids.split(",") if a.ids else None, a.k)
    if a.raw:
        Path(a.raw).write_text(json.dumps(results), encoding="utf-8")
        return 0
    for r in results:
        print(("pass " if r["passed"] else "fail ") + r["id"])
    if a.report:
        by = {}
        for r in results:
            by.setdefault(r["covers"], []).append(r)
        for line, rs in by.items():
            print(f"# {sum(r['passed'] for r in rs)}/{len(rs)}  {line}", file=sys.stderr)
        for r in results:
            if not r["passed"]:
                print(f"# fail {r['id']}: {r['outcomes']} {r['errors'][:1]}", file=sys.stderr)
        print(f"# cost ${sum(r['cost'] for r in results):.3f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
