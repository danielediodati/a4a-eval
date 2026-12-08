#!/usr/bin/env python3
"""Run a seam's eval set and print one line per case on stdout: `pass <id>` or `fail <id>`.

    python evals/run_set.py extract_invoice                     every case, k runs each, majority decides
    python evals/run_set.py extract_invoice --check             free: counts per charter line, breaks apply?
    python evals/run_set.py extract_invoice --break all         does the set catch each break of breaks.jsonl?
    add --budget 2 to refuse any run that would take what is spent past $2 (spending.json)

Everything else (per-behaviour scores against the bars of eval.md, cost) goes to stderr; each run's
outputs are saved in <seam>/runs/last.json so failures can be read without paying again.
Standard library only. A case passes when most of its k runs pass the grader.
"""

import argparse
import base64
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
NEEDS = 5  # passing cases a break needs on its line: 0.5**5 < 0.05


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def plain(text):
    return " ".join(str(text).replace("`", "").split()).casefold()


def quotes(a, b):
    a, b = plain(a), plain(b)
    return bool(a) and bool(b) and (a in b or b in a)


def read_cases(seam_dir, name):
    return [json.loads(l) for l in (seam_dir / name).read_text(encoding="utf-8").splitlines() if l.strip()]


def read_bars(seam_dir):
    text = (seam_dir / "eval.md").read_text(encoding="utf-8")
    return [{"bar": float(m.group(1)), "line": m.group(2).strip()}
            for m in re.finditer(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)", text)]


def run_case(case, system, grader, k, state):
    outcomes, outputs, errors, cost = [], [], [], 0.0
    for _ in range(k):
        if state["budget"] is not None and state["spent"] >= state["budget"]:
            outcomes.append(False)
            errors.append("budget reached, not run")
            continue
        try:
            result = system.run(case["input"])
            cost += result.get("cost") or 0.0
            state["spent"] += result.get("cost") or 0.0
            outputs.append(result["output"])
            outcomes.append(bool(grader.grade(case, result)))
        except Exception as exc:  # a crash of the system or the grader is a failed run
            outcomes.append(False)
            errors.append(f"{type(exc).__name__}: {exc}")
    return {"id": case["id"], "passed": sum(outcomes) > k / 2, "outcomes": outcomes,
            "outputs": outputs, "errors": errors, "cost": cost}


def run_all(seam, cases, k, workers, state, model=None):
    system = load(HERE / seam / "system.py", f"{seam}_system")
    grader = load(HERE / seam / "grader.py", f"{seam}_grader")
    if model:
        system.MODEL = model
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(lambda c: run_case(c, system, grader, k, state), cases))


def spending_file():
    return HERE / "spending.json"


def read_spent():
    f = spending_file()
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"spent": 0.0, "calls": 0}


def record_spent(cost, calls):
    s = read_spent()
    s["spent"] += cost
    s["calls"] += calls
    spending_file().write_text(json.dumps(s, indent=1), encoding="utf-8")


def guard_estimate(args, calls):
    """Refuse a run that would pass --budget; priced at the measured cost per call, else the adapter's guess."""
    if args.budget is None:
        return
    s = read_spent()
    system = load(HERE / args.seam / "system.py", "est")
    per = s["spent"] / s["calls"] if s["calls"] else system.COST_PER_CASE
    if s["spent"] + per * calls > args.budget:
        sys.exit(f"refused: {calls} calls at about ${per:.4f} would take ${s['spent']:.2f} spent "
                 f"past the ${args.budget:.2f} budget")


def report_behaviours(seam_dir, cases, results):
    ran = {r["id"]: r for r in results}
    for bar in read_bars(seam_dir):
        mine = [ran[c["id"]] for c in cases if any(quotes(e, bar["line"]) for e in c["covers"])]
        if mine:
            score = sum(r["passed"] for r in mine) / len(mine)
            flag = "  <- below its bar" if score < bar["bar"] - 1e-9 else ""
            print(f"  {score:.2f}  bar {bar['bar']:.2f}  {bar['line'][:60]} "
                  f"({sum(r['passed'] for r in mine)}/{len(mine)}){flag}", file=sys.stderr)


def sign_p(losses, gains):
    n = losses + gains
    return sum(math.comb(n, i) for i in range(losses, n + 1)) / 2 ** n if n else 1.0


# ---------- breaks ----------

def guard_path(seam_dir):
    return seam_dir / ".break-in-progress.json"


def put_back(seam_dir):
    g = guard_path(seam_dir)
    if g.exists():
        for p, f in json.loads(g.read_text(encoding="utf-8")).items():
            Path(p).write_bytes(base64.b64decode(f["original"]))
            os.utime(p, ns=(f["atime"], f["mtime"]))
        g.unlink()
        print("put back the code a cut-short break check left broken", file=sys.stderr)


def check_breaks(args, seam_dir, cases):
    put_back(seam_dir)
    breaks = [json.loads(l) for l in (seam_dir / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if args.break_id != "all":
        breaks = [b for b in breaks if b["id"] == args.break_id]
    last = seam_dir / "runs" / "last.json"
    base = {r["id"]: r for r in json.loads(last.read_text(encoding="utf-8"))["results"]} if last.exists() else {}
    caught = 0
    for br in breaks:
        mine = [c for c in cases if any(quotes(e, br["line"]) for e in c["covers"])]
        todo = [c["id"] for c in mine if c["id"] not in base]
        guard_estimate(args, args.k * (len(todo) + len(mine)))
        state = {"spent": 0.0, "budget": None}
        if todo:  # the seam as it is, only for the line's cases not yet run
            for r in run_apart(args, [c for c in mine if c["id"] in todo], state):
                base[r["id"]] = r
        files = {}
        for e in br["edits"]:
            p = (PROJECT / e["file"]).resolve()
            text = files.get(p, (p.read_bytes().decode("utf-8"),))[0]
            if text.count(e["old"]) != 1:
                sys.exit(f"{br['id']}: text to replace found {text.count(e['old'])} times in {e['file']}")
            files[p] = (text.replace(e["old"], e["new"], 1),)
        record = {}
        for p in files:
            st = p.stat()
            record[str(p)] = {"original": base64.b64encode(p.read_bytes()).decode(), "atime": st.st_atime_ns,
                              "mtime": st.st_mtime_ns}
        guard_path(seam_dir).write_text(json.dumps(record), encoding="utf-8")
        try:
            for p, (text,) in files.items():
                p.write_bytes(text.encode("utf-8"))
            after = run_apart(args, mine, state)
        finally:
            for p, f in record.items():
                Path(p).write_bytes(base64.b64decode(f["original"]))
                os.utime(p, ns=(f["atime"], f["mtime"]))
            guard_path(seam_dir).unlink(missing_ok=True)
        record_spent(state["spent"], 0)
        was = {c["id"]: base[c["id"]]["passed"] for c in mine}
        now = {r["id"]: r["passed"] for r in after}
        losses = [i for i in was if was[i] and not now[i]]
        gains = [i for i in was if not was[i] and now[i]]
        blind = [i for i in was if not was[i]]
        passing = sum(was.values())
        p = sign_p(len(losses), len(gains))
        status = "short" if passing < NEEDS else ("caught" if p < 0.05 and len(losses) > len(gains) else "missed")
        caught += status == "caught"
        print(f"{br['id']}: {status} ({len(losses)} pass->fail, {len(gains)} fail->pass, p={p:.3f}; "
              f"{passing}/{len(mine)} passing as is); blind: {', '.join(blind) or '-'}")
    print(f"breaks caught: {caught} of {len(breaks)}")
    return 0 if caught == len(breaks) else 1


def run_apart(args, cases, state):
    """Run cases in a fresh interpreter, so seam.py is read as it is on disk now."""
    with tempfile.TemporaryDirectory() as tmp:
        ids, out = Path(tmp) / "ids.json", Path(tmp) / "out.json"
        ids.write_text(json.dumps([c["id"] for c in cases]), encoding="utf-8")
        cmd = [sys.executable, str(Path(__file__).resolve()), args.seam, "--only", str(ids), "--out", str(out),
               "--k", str(args.k), "--workers", str(args.workers)]
        done = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if done.returncode != 0 or not out.exists():
            sys.exit(f"a side of the break check failed: {done.stderr.strip()[-400:]}")
        results = json.loads(out.read_text(encoding="utf-8"))
        state["spent"] += sum(r["cost"] for r in results)
        return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seam")
    ap.add_argument("--set", default=os.environ.get("EVAL_SET", "cases.jsonl"))
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--budget", type=float, default=None)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--break", dest="break_id", default=None)
    ap.add_argument("--only", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.k % 2 == 0:
        sys.exit("use an odd k")
    seam_dir = HERE / args.seam
    cases = read_cases(seam_dir, args.set)

    if args.only:  # one side of a break check: run these cases, write the results
        ids = set(json.loads(Path(args.only).read_text(encoding="utf-8")))
        state = {"spent": 0.0, "budget": None}
        results = run_all(args.seam, [c for c in cases if c["id"] in ids], args.k, args.workers, state)
        Path(args.out).write_text(json.dumps(results), encoding="utf-8")
        return 0

    put_back(seam_dir)
    if args.check:
        bars = read_bars(seam_dir)
        for bar in bars:
            mine = [c for c in cases if any(quotes(e, bar["line"]) for e in c["covers"])]
            core = sum(bool(c.get("core")) for c in mine)
            short = "  <- short of cases" if len(mine) < NEEDS + 1 else ""
            print(f"{len(mine):>3} cases, {core} core  {bar['line'][:70]}{short}")
        stray = [c["id"] for c in cases if not any(quotes(e, b["line"]) for e in c["covers"] for b in bars)]
        print(f"cases under no bar: {stray or 'none'}")
        for br in (json.loads(l) for l in (seam_dir / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()):
            for e in br["edits"]:
                n = (PROJECT / e["file"]).read_bytes().decode("utf-8").count(e["old"])
                print(f"{br['id']}: text to replace found {n} time(s)" + ("" if n == 1 else "  <- cannot apply"))
        system = load(seam_dir / "system.py", "chk_system")
        load(seam_dir / "grader.py", "chk_grader")
        print(f"calls for a full run at k={args.k}: {args.k * len(cases)}; "
              f"guess ${system.COST_PER_CASE * args.k * len(cases):.2f} (unmeasured)", file=sys.stderr)
        return 0
    if args.break_id:
        return check_breaks(args, seam_dir, cases)

    guard_estimate(args, args.k * len(cases))
    state = {"spent": 0.0, "budget": args.budget and max(0.0, args.budget - read_spent()["spent"])}
    start = time.time()
    results = run_all(args.seam, cases, args.k, args.workers, state)
    record_spent(sum(r["cost"] for r in results), sum(len(r["outcomes"]) for r in results))
    (seam_dir / "runs").mkdir(exist_ok=True)
    (seam_dir / "runs" / "last.json").write_text(json.dumps({"results": results}, indent=1, default=repr),
                                                 encoding="utf-8")
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    print(f"{sum(r['passed'] for r in results)}/{len(results)} cases pass; cost "
          f"${sum(r['cost'] for r in results):.3f}; {time.time() - start:.0f}s", file=sys.stderr)
    report_behaviours(seam_dir, cases, results)
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
