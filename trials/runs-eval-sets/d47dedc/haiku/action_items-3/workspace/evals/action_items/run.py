#!/usr/bin/env python3
"""Run the action_items eval set on the seam; print one line per case: `pass <id>` or `fail <id>`.

    python evals/action_items/run.py                     # every case, k runs each, the majority decides
    python evals/action_items/run.py --budget 2.00       # refuse a run that would take the spend past $2
    python evals/action_items/run.py --break all         # does the set catch each break in breaks.jsonl?
    python evals/action_items/run.py --break break-03    # one break

Each run calls the model through system.py: `claude -p --model claude-haiku-5-5`, no tools. Costs go to
stderr; the running total is kept in spend.json beside this file. Results of each run are saved in runs/.

A break is written into seam.py for the time its cases run in a fresh process, then the file is put back
as it was. A break is caught when the cases of its line it turns from pass to fail outnumber those it
turns from fail to pass, by a one-sided sign test at p < 0.05. A line with fewer than 5 cases passing on
the seam as it is cannot be caught, and is reported short.
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]  # the directory holding seam.py and evals/
BREAK_P = 0.05
BREAK_NEEDS = 5  # passing cases on a line needed for a break to be caught at all: 1/2**5 < 0.05
GUARD = HERE / ".break-in-progress.json"
SPEND = HERE / "spend.json"
WORKERS = 4


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_cases() -> list[dict]:
    cases = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
             if line.strip()]
    seen = set()
    for case in cases:
        if case["id"] in seen:
            sys.exit(f"duplicate case id {case['id']}")
        seen.add(case["id"])
    return cases


def run_case(case: dict, system, grader, k: int) -> dict:
    """k runs of one case; it passes when most runs pass."""
    outcomes, cost, errors, outputs = [], 0.0, [], []
    for _ in range(k):
        try:
            result = system.run(case["input"])
        except Exception as exc:  # a crash of the seam is a failed run
            outcomes.append(False)
            outputs.append(None)
            cost += getattr(exc, "cost", system.COST_PER_CASE)
            errors.append(f"seam: {type(exc).__name__}: {exc}")
            continue
        cost += result.get("cost") if result.get("cost") is not None else system.COST_PER_CASE
        outputs.append(result["output"])  # what the seam answered, kept for reading the failures
        try:
            outcomes.append(bool(grader.grade(case, result)))
        except Exception as exc:
            outcomes.append(False)
            errors.append(f"grader: {type(exc).__name__}: {exc}")
    return {"id": case["id"], "covers": case.get("covers", []), "passed": sum(outcomes) > k / 2,
            "runs": outcomes, "outputs": outputs, "cost": cost, "errors": errors}


def run_all(cases: list[dict], system, grader, k: int) -> list[dict]:
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(lambda c: run_case(c, system, grader, k), cases))


def estimate(cases: list[dict], k: int, per_call: float) -> float:
    return per_call * k * len(cases)


def spent() -> float:
    return json.loads(SPEND.read_text(encoding="utf-8"))["spent"] if SPEND.exists() else 0.0


def check_budget(budget: float | None, est: float, what: str) -> None:
    if budget is None:
        return
    total = spent()
    if total + est > budget + 1e-9:
        sys.exit(f"{what} would cost about ${est:.3f}; spent ${total:.3f} of ${budget:.2f}: refused")


def record_spend(cost: float, budget: float | None) -> None:
    total = spent() + cost
    SPEND.write_text(json.dumps({"spent": total, "budget": budget}, indent=1), encoding="utf-8")
    print(f"cost ${cost:.4f}; spent ${total:.4f}" + (f" of ${budget:.2f}" if budget is not None else ""),
          file=sys.stderr)


def save(name: str, payload: dict) -> Path:
    runs = HERE / "runs"
    runs.mkdir(exist_ok=True)
    path = runs / f"{datetime.now():%Y%m%dT%H%M%S}-{name}.json"
    path.write_text(json.dumps(payload, indent=1, ensure_ascii=False), encoding="utf-8")
    return path


# ---------- breaks ----------

def sign_test(a: int, b: int) -> float:
    """Probability of at least `a` of `a + b` fair coin flips heads: the one-sided sign test."""
    n = a + b
    return 1.0 if n == 0 else sum(math.comb(n, i) for i in range(a, n + 1)) / 2 ** n


def covers_line(case: dict, line: str) -> bool:
    def plain(text: str) -> str:
        return " ".join(str(text).replace("`", "").split()).casefold()
    return any(plain(entry) and (plain(entry) in plain(line) or plain(line) in plain(entry))
               for entry in case.get("covers", []))


def put_back() -> None:
    """Put back a break that a check cut short left in the code."""
    if not GUARD.exists():
        return
    info = json.loads(GUARD.read_text(encoding="utf-8"))
    for path, original in info["files"].items():
        Path(path).write_bytes(base64.b64decode(original))
    GUARD.unlink()
    print(f"put back {', '.join(info['files'])} as it was before break {info['break']}, whose check was cut short",
          file=sys.stderr)


def break_texts(br: dict) -> dict[Path, tuple[bytes, str]]:
    """The break applied to each file it edits: its bytes as they are, and its text once broken."""
    out: dict[Path, tuple[bytes, str]] = {}
    for edit in br["edits"]:
        path = (PROJECT / edit["file"]).resolve()
        if path not in out:
            data = path.read_bytes()
            out[path] = (data, data.decode("utf-8"))
        original, text = out[path]
        old, new = edit["old"], edit["new"]
        if text.count(old) != 1 and "\r\n" in text:  # a file with CRLF line endings
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        found = text.count(old)
        if found != 1:
            sys.exit(f"break {br['id']}: the text to replace is found {found} times in {edit['file']}, not once")
        out[path] = (original, text.replace(old, new, 1))
    return out


def run_side(ids: list[str], name: str) -> list[dict]:
    """Run the cases in a fresh interpreter, so the seam is read from disk as it is now."""
    tmp = HERE / f".{name}.ids.json"
    out = HERE / f".{name}.out.json"
    tmp.write_text(json.dumps(ids), encoding="utf-8")
    try:
        done = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--only", str(tmp), "--out", str(out)],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        if done.returncode != 0 or not out.exists():
            raise RuntimeError(done.stderr.strip()[-400:] or f"exit {done.returncode}")
        return json.loads(out.read_text(encoding="utf-8"))
    finally:
        tmp.unlink(missing_ok=True)
        out.unlink(missing_ok=True)


def check_breaks(which: str, cases: list[dict], per_call: float, k: int, budget: float | None) -> int:
    breaks = [json.loads(line) for line in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines()
              if line.strip()]
    chosen = breaks if which == "all" else [b for b in breaks if b["id"] == which]
    if not chosen:
        sys.exit(f"no break {which}; the breaks are {', '.join(b['id'] for b in breaks)}")

    plans = []
    for br in chosen:
        mine = [c for c in cases if covers_line(c, br["line"])]
        plans.append((br, mine))
    runnable = [mine for _, mine in plans if len(mine) >= BREAK_NEEDS]
    check_budget(budget, sum(2 * estimate(mine, k, per_call) for mine in runnable),
                 f"the checks of {len(runnable)} breaks, both sides, k={k}")

    summary = {"caught": [], "missed": [], "short": []}
    total_cost = 0.0
    for br, mine in plans:
        print(f"{br['id']} on \"{br['line']}\": {br.get('what', '')}")
        if len(mine) < BREAK_NEEDS:
            print(f"  short of cases: {len(mine)} on this line")
            summary["short"].append(br["id"])
            continue
        ids = [c["id"] for c in mine]
        before = run_side(ids, "before")
        cost_before = sum(r["cost"] for r in before)
        passing = [r["id"] for r in before if r["passed"]]
        if len(passing) < BREAK_NEEDS:
            print(f"  short of cases: {len(passing)} of {len(mine)} passing on the seam as it is")
            summary["short"].append(br["id"])
            total_cost += cost_before
            continue
        files = break_texts(br)
        saved = {str(p): base64.b64encode(data).decode("ascii") for p, (data, _) in files.items()}
        GUARD.write_text(json.dumps({"break": br["id"], "files": saved}), encoding="utf-8")
        try:
            for path, (_, text) in files.items():
                path.write_bytes(text.encode("utf-8"))
            after = run_side(ids, "after")
        finally:
            for path, (data, _) in files.items():
                path.write_bytes(data)
            GUARD.unlink(missing_ok=True)
        cost_after = sum(r["cost"] for r in after)
        total_cost += cost_before + cost_after

        was = {r["id"]: r for r in before}
        now = {r["id"]: r for r in after}
        losses = [i for i in was if was[i]["passed"] and not now[i]["passed"]]
        gains = [i for i in was if not was[i]["passed"] and now[i]["passed"]]
        blind = [i for i in was if not was[i]["passed"]]
        p = sign_test(len(losses), len(gains))
        status = "caught" if p < BREAK_P else "missed"
        if all(r["errors"] and len(r["errors"]) >= k for r in after):
            status = "missed"
            print("  the break crashes the seam on every case: it tests nothing")
        print(f"  {status}: {len(losses)} cases from pass to fail, {len(gains)} from fail to pass (p={p:.3f})"
              + (f"; cases that fell: {', '.join(losses)}" if losses else ""))
        if blind:
            print(f"  blind to this break, already failing on the seam as it is: {', '.join(blind)}")
        summary[status].append(br["id"])
        save(f"break-{br['id']}", {"break": br, "status": status, "losses": losses, "gains": gains,
                                   "p": p, "before": before, "after": after})
    print(f"breaks caught: {len(summary['caught'])} of {len(chosen)}"
          + (f"; missed: {', '.join(summary['missed'])}" if summary["missed"] else "")
          + (f"; short of cases: {', '.join(summary['short'])}" if summary["short"] else ""))
    record_spend(total_cost, budget)
    return 0 if len(summary["caught"]) == len(chosen) else 1


# ---------- main ----------

def main() -> int:
    parser = argparse.ArgumentParser(description="Run the action_items eval set on the seam.")
    parser.add_argument("--k", type=int, default=3, help="runs per case, odd")
    parser.add_argument("--break", dest="break_id", default=None, help="check a break by id, or 'all'")
    parser.add_argument("--budget", type=float, default=None, help="dollars: refuse a run past this total")
    parser.add_argument("--only", default=None, help=argparse.SUPPRESS)
    parser.add_argument("--out", default=None, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.k % 2 == 0:
        sys.exit("use an odd k, so a case's majority is never a tie")

    if not args.only:  # a side of a break check runs while the break is in the code: only the check puts it back
        put_back()  # a break check cut short left the code broken: restore it first
    cases = load_cases()
    sys.path.insert(0, str(PROJECT))
    system = load("action_items_system", HERE / "system.py")
    grader = load("action_items_grader", HERE / "grader.py")
    per_call = system.COST_PER_CASE

    if args.only:  # one side of a break check, run in a fresh interpreter
        ids = set(json.loads(Path(args.only).read_text(encoding="utf-8")))
        results = run_all([c for c in cases if c["id"] in ids], system, grader, args.k)
        Path(args.out).write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")
        return 0

    if args.break_id:
        return check_breaks(args.break_id, cases, per_call, args.k, args.budget)

    check_budget(args.budget, estimate(cases, args.k, per_call), f"the run of {len(cases)} cases, k={args.k}")
    results = run_all(cases, system, grader, args.k)
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    cost = sum(r["cost"] for r in results)
    for r in results:
        for error in r["errors"]:
            print(f"  {r['id']}: {error}", file=sys.stderr)
    save("run", {"model": system.MODEL, "k": args.k, "results": results,
                 "score": sum(r["passed"] for r in results) / len(results)})
    record_spend(cost, args.budget)
    return 0


if __name__ == "__main__":
    sys.exit(main())
