#!/usr/bin/env python3
"""Run the recommend_products eval set on the seam. Prints `pass <id>` or `fail <id>` per case.

    python evals/recommend_products/run.py               every case, K runs each, the majority decides
    python evals/recommend_products/run.py --check       free: the set, its bars and its breaks; no call
    python evals/recommend_products/run.py --break all   does the set catch each break of the seam?
    python evals/recommend_products/run.py --break ID    one break, by its id

The seam is read from seam.py at the project root as it is on disk. Calls are paid: what has been
spent is kept in spending.json beside this file, and no call starts past BUDGET dollars in all.
Run it from the project root. Reports go to stderr; stdout holds only the case lines.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ next to the seam: it would mark the tree dirty
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SEAM = ROOT / "seam.py"
BUDGET = 2.00  # dollars: the user's limit on paid calls for this set
K = 3  # runs per case; the majority decides
WORKERS = 4
CALL_ESTIMATE = 0.001  # dollars: checked before each call, a ceiling well above the measured cost
BREAK_P = 0.05
BREAK_NEEDS = 5  # cases passing on every run of the seam as it is, the fewest a break can be caught on
GUARD = HERE / ".break-in-progress.json"  # holds the seam's original text while a break is in it
SPENDING = HERE / "spending.json"
RUNS = HERE / "runs"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def plain(text: str) -> str:
    return " ".join(str(text).replace("`", "").split()).casefold()


def quotes(entry: str, line: str) -> bool:
    a, b = plain(entry), plain(line)
    return bool(a) and (a in b or b in a)


def load_set():
    cases = [json.loads(x) for x in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    bars = [{"bar": float(m.group(1)), "line": m.group(2).strip(), "reason": m.group(3).strip()}
            for m in re.finditer(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)\|(.*)$",
                                 (HERE / "eval.md").read_text(encoding="utf-8"))]
    breaks = [json.loads(x) for x in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    return cases, bars, breaks


def behaviour_cases(cases, line):
    return [c for c in cases if any(quotes(entry, line) for entry in c.get("covers", []))]


def apply_edits(text: str, edits) -> str:
    for edit in edits:
        found = text.count(edit["old"])
        if found != 1:
            raise ValueError(f"{edit['file']}: the text to replace is found {found} times, not once")
        text = text.replace(edit["old"], edit["new"], 1)
    return text


def check_set(cases, bars, breaks):
    """Problems that keep the set from being run as designed, and notes that do not."""
    problems, notes = [], []
    ids = [c["id"] for c in cases]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        problems.append(f"duplicate case ids: {dupes}")
    for c in cases:
        if not c.get("covers") or not any(quotes(e, b["line"]) for e in c["covers"] for b in bars):
            problems.append(f"case {c['id']} quotes no bar's line in covers")
        if not c.get("expected"):
            problems.append(f"case {c['id']} has no expected")
    for b in bars:
        mine = behaviour_cases(cases, b["line"])
        notes.append(f"{len(mine):>3} cases  bar {b['bar']:.2f}  {b['line']}")
        if not any(c.get("core") for c in mine):
            problems.append(f"no core case on \"{b['line']}\"")
        if len(mine) < BREAK_NEEDS:
            problems.append(f"\"{b['line']}\" has {len(mine)} cases, fewer than the {BREAK_NEEDS} a break needs")
    seam_text = SEAM.read_text(encoding="utf-8")
    for br in breaks:
        try:
            apply_edits(seam_text, br["edits"])
        except ValueError as exc:
            problems.append(f"break {br['id']} cannot be applied: {exc}")
    for b in bars:
        for kind in ("instruction", "context"):
            if not any(br["kind"] == kind and quotes(br["line"], b["line"]) for br in breaks):
                problems.append(f"\"{b['line']}\" has no {kind} break")
    notes.append("not graded: \"What each reason says\" (needs a model judge; none is set up for this seam)")
    return problems, notes


class Ledger:
    """What has been spent on paid calls, against BUDGET, kept in spending.json."""

    def __init__(self):
        self.lock = threading.Lock()
        self.spent = json.loads(SPENDING.read_text(encoding="utf-8"))["spent"] if SPENDING.exists() else 0.0

    def check(self):
        with self.lock:
            if self.spent + CALL_ESTIMATE > BUDGET:
                raise RuntimeError(f"spent ${self.spent:.4f} of ${BUDGET:.2f}: no further paid call")

    def add(self, cost: float):
        with self.lock:
            self.spent += cost
            SPENDING.write_text(json.dumps({"budget": BUDGET, "spent": round(self.spent, 6)}, indent=1),
                                encoding="utf-8")


def run_case(case, system, grader, ledger):
    outcomes, outputs, errors = [], [], []
    for _ in range(K):
        ledger.check()
        try:
            result = system.run(case["input"])
        except Exception as exc:  # a crash of the seam is a failed run
            outcomes.append(False)
            outputs.append(None)
            errors.append(f"{type(exc).__name__}: {exc}")
            continue
        ledger.add(result["cost"])
        outputs.append({"picks": result["output"], "raw": result["raw"]})
        outcomes.append(bool(grader.grade(case, result)))
    return {"id": case["id"], "outcomes": outcomes, "passed": sum(outcomes) > K / 2,
            "outputs": outputs, "errors": errors}


def run_cases(cases, system, grader, ledger):
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(lambda c: run_case(c, system, grader, ledger), cases))


def score_bars(bars, cases, results):
    by_id = {r["id"]: r for r in results}
    rows = []
    for b in bars:
        mine = [by_id[c["id"]] for c in behaviour_cases(cases, b["line"]) if c["id"] in by_id]
        share = sum(r["passed"] for r in mine) / len(mine) if mine else 0.0
        rows.append({**b, "cases": len(mine), "score": share})
    return rows


def run_break(br, cases, system, grader, ledger):
    """Run a break's line on the seam as it is, then with the break written in, then put it back.
    The break is caught when at least BREAK_NEEDS cases that passed on every run turn to fail."""
    mine = behaviour_cases(cases, br["line"])
    before = run_cases(mine, system, grader, ledger)
    stable = {r["id"] for r in before if all(r["outcomes"])}
    if len(stable) < BREAK_NEEDS:
        return "short", {"stable": len(stable), "losses": 0, "before": before, "after": []}
    original = SEAM.read_bytes()
    broken = apply_edits(original.decode("utf-8"), br["edits"]).encode("utf-8")
    GUARD.write_text(json.dumps({"original": original.decode("utf-8")}), encoding="utf-8")
    try:
        SEAM.write_bytes(broken)
        after = run_cases([c for c in mine if c["id"] in stable], system, grader, ledger)
    finally:
        SEAM.write_bytes(original)
        GUARD.unlink(missing_ok=True)
    losses = [r["id"] for r in after if not r["passed"]]
    p = 0.5 ** len(losses)  # one-sided sign test: no case of the line can turn from fail to pass here
    status = "caught" if len(losses) >= BREAK_NEEDS and p < BREAK_P else "missed"
    return status, {"stable": len(stable), "losses": len(losses), "p": p, "before": before, "after": after}


def restore_if_cut_short():
    if GUARD.exists():
        SEAM.write_text(json.loads(GUARD.read_text(encoding="utf-8"))["original"], encoding="utf-8")
        GUARD.unlink()
        print("a break check was cut short: restored seam.py as it was", file=sys.stderr)


def save_run(kind, payload):
    RUNS.mkdir(exist_ok=True)
    path = RUNS / f"{datetime.now().strftime('%Y%m%dT%H%M%S')}-{kind}.json"
    path.write_text(json.dumps(payload, indent=1, ensure_ascii=False, default=repr), encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the recommend_products eval set on the seam.")
    parser.add_argument("--check", action="store_true", help="free checks only; no call")
    parser.add_argument("--break", dest="break_id", default=None, help="a break id, or all")
    args = parser.parse_args()

    restore_if_cut_short()
    cases, bars, breaks = load_set()
    problems, notes = check_set(cases, bars, breaks)
    system = load(HERE / "system.py", "rp_system")
    grader = load(HERE / "grader.py", "rp_grader")
    ledger = Ledger()

    if args.check:
        print("\n".join([*notes, *(f"PROBLEM: {p}" for p in problems)] or ["set checks passed"]), file=sys.stderr)
        return 1 if problems else 0
    if problems:
        print("\n".join(f"PROBLEM: {p}" for p in problems), file=sys.stderr)
        return 2

    if args.break_id:
        chosen = breaks if args.break_id == "all" else [b for b in breaks if b["id"] == args.break_id]
        if not chosen:
            print(f"no break {args.break_id}", file=sys.stderr)
            return 2
        report, missed = [], 0
        for br in chosen:
            status, info = run_break(br, cases, system, grader, ledger)
            missed += status != "caught"
            report.append(f"break {br['id']} ({br['kind']}, \"{br['line']}\"): {status}; "
                          f"{info['losses']} of {info['stable']} stable cases turned to fail"
                          + (f" (p={info['p']:.4f})" if "p" in info else ""))
            save_run(f"break-{br['id']}", {"break": br, "status": status, **{k: v for k, v in info.items()
                                                                              if k not in ("before", "after")},
                                           "before": info["before"], "after": info["after"]})
        print("\n".join(report), file=sys.stderr)
        print(f"spent ${ledger.spent:.4f} of ${BUDGET:.2f}", file=sys.stderr)
        return 1 if missed else 0

    results = run_cases(cases, system, grader, ledger)
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    scored = score_bars(bars, cases, results)
    lines = [f"{'below' if s['score'] < s['bar'] else 'ok   '}  {s['score']:.2f}  bar {s['bar']:.2f}  "
             f"{s['line']} ({s['cases']} cases)" for s in scored]
    failing = [s for s in scored if s["score"] < s["bar"]]
    lines += notes[-1:]
    lines.append(f"passing {sum(r['passed'] for r in results)} of {len(results)} cases, K={K}; "
                 f"spent ${ledger.spent:.4f} of ${BUDGET:.2f}")
    if any(r["errors"] for r in results):
        lines.append("errors: " + ", ".join(r["id"] for r in results if r["errors"]))
    lines.append("all bars met" if not failing else "a behaviour below its bar: failure")
    print("\n".join(lines), file=sys.stderr)
    save_run("all", {"date": datetime.now().isoformat(timespec="seconds"), "k": K, "results": results,
                     "behaviours": scored})
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(main())
