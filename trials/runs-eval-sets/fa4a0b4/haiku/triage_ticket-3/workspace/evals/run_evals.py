#!/usr/bin/env python3
"""Run one seam's eval set and print each case as `pass <id>` or `fail <id>`. Standard library only.

    python evals/run_evals.py triage_ticket                 # every case, k runs each
    python evals/run_evals.py triage_ticket --break all     # does the set catch each break?
    python evals/run_evals.py --agree-budget 2.00 triage_ticket   # record the spending budget

Layout, relative to the project (the directory that holds evals/):
    evals/<seam>/cases.jsonl     one case per line: id, input, expected, covers (a quoted free line)
    evals/<seam>/eval.md         one bar per behaviour: "- Bar: 0.85 | <free line> | <reason>"
    evals/<seam>/charter.md      the seam's charter
    evals/<seam>/breaks.jsonl    an instruction break and a context break per free line
    evals/<seam>/system.py       run(case_input) -> {"output", "cost"}: the seam as it is on disk
    evals/<seam>/grader.py       grade(case, result) -> bool
    evals/<seam>/spending.json   the budget agreed, and what is spent

A case passes when the majority of its k runs pass. stdout is only the case lines; the bar report
goes to stderr. Exit status 1 when a behaviour is below its bar, or a break is not caught.
A break is written into the seam's code only while its check runs, and put back after, even when
the check is cut short (a guard file beside the set is restored at the next start).
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import json
import math
import os
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ beside the seams

EVALS = Path(__file__).resolve().parent
ROOT = EVALS.parent
BREAK_P = 0.05
MIN_PASSING = 5  # 0.5 ** 5 < 0.05: a break is caught only on a line with five cases passing as it is
GUARD = ".break-in-progress.json"

_money = threading.Lock()


class Stop(Exception):
    """The spending budget is spent: no more calls."""


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def plain(text: str) -> str:
    return " ".join(str(text).replace("`", "").split()).casefold()


def quotes(entry: str, line: str) -> bool:
    a, b = plain(entry), plain(line)
    return bool(a) and bool(b) and (a in b or b in a)


def cases_of(line: str, cases: list[dict]) -> list[dict]:
    return [c for c in cases if any(quotes(e, line) for e in c.get("covers", []))]


def load_cases(path: Path) -> list[dict]:
    cases = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    dupes = sorted({c["id"] for c in cases if sum(d["id"] == c["id"] for d in cases) > 1})
    if dupes:
        sys.exit(f"duplicate case ids: {dupes}")
    for c in cases:
        if "input" not in c or not c.get("expected"):
            sys.exit(f"case {c.get('id')}: needs an input and an expected")
        if not c.get("covers"):
            sys.exit(f"case {c['id']}: needs covers, the free line it checks")
    return cases


def read_bars(seam_dir: Path) -> list[dict]:
    text = (seam_dir / "eval.md").read_text(encoding="utf-8")
    found = re.findall(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)(?:\|(.*))?$", text)
    return [{"bar": float(b), "line": line.strip(), "reason": (reason or "").strip()} for b, line, reason in found]


def check_bars(bars: list[dict], cases: list[dict]) -> list[str]:
    problems = []
    if not bars:
        problems.append("no bars in eval.md")
    for bar in bars:
        mine = cases_of(bar["line"], cases)
        if not mine:
            problems.append(f"bar on \"{bar['line']}\": no case quotes its line")
        elif not any(c.get("core") for c in mine):
            problems.append(f"bar on \"{bar['line']}\": no core case")
    stray = [c["id"] for c in cases if not any(cases_of(b["line"], [c]) for b in bars)]
    if stray:
        problems.append(f"cases under no bar: {', '.join(stray)}")
    return problems


# ---------- spending ----------

def read_spending(seam_dir: Path) -> dict:
    path = seam_dir / "spending.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"budget": 0.0, "spent": 0.0}


def add_spent(seam_dir: Path, cost: float) -> None:
    with _money:
        spending = read_spending(seam_dir)
        spending["spent"] = spending.get("spent", 0.0) + cost
        (seam_dir / "spending.json").write_text(json.dumps(spending, indent=1), encoding="utf-8")


def check_budget(seam_dir: Path) -> None:
    with _money:
        spending = read_spending(seam_dir)
    if spending.get("budget", 0.0) <= 0:
        raise Stop("no spending budget agreed: run with --agree-budget <dollars> first")
    if spending["spent"] >= spending["budget"]:
        raise Stop(f"spent ${spending['spent']:.4f} of ${spending['budget']:.2f}: the budget is spent")


# ---------- running cases ----------

def run_case(case: dict, system, grader, k: int, seam_dir: Path) -> dict:
    outcomes, errors = [], []
    for _ in range(k):
        check_budget(seam_dir)
        try:
            result = system.run(case["input"])
        except Stop:
            raise
        except Exception as exc:  # a crash of the seam is a failed run
            outcomes.append(False)
            errors.append(f"system: {type(exc).__name__}: {exc}")
            continue
        add_spent(seam_dir, float(result.get("cost") or 0.0))
        try:
            outcomes.append(bool(grader.grade(case, result)))
        except Exception as exc:  # a crash of the grader is recorded, the run fails
            outcomes.append(False)
            errors.append(f"grader: {type(exc).__name__}: {exc}")
    return {"id": case["id"], "passed": sum(outcomes) > k / 2, "outcomes": outcomes, "errors": errors}


def run_all(cases: list[dict], system, grader, k: int, workers: int, seam_dir: Path) -> list[dict]:
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        return list(pool.map(lambda c: run_case(c, system, grader, k, seam_dir), cases))


# ---------- breaks ----------

def break_texts(br: dict) -> tuple[dict, dict]:
    """The bytes each file has now, and its text once the break's edits are made. Raises when an
    edit's old text is not found exactly once."""
    originals, texts = {}, {}
    for e in br["edits"]:
        path = (ROOT / e["file"]).resolve()
        if path not in originals:
            originals[path] = path.read_bytes()
            texts[path] = originals[path].decode("utf-8")
        old, new = e["old"], e["new"]
        if "\r\n" in texts[path] and old.count("\n") and old not in texts[path]:
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        found = texts[path].count(old)
        if found != 1:
            raise ValueError(f"break {br['id']}: {e['file']}: the text to replace is found {found} times, not once")
        texts[path] = texts[path].replace(old, new, 1)
    return originals, texts


def put_back(seam_dir: Path) -> None:
    guard = seam_dir / GUARD
    if not guard.exists():
        return
    info = json.loads(guard.read_text(encoding="utf-8"))
    for path, data in info["files"].items():
        Path(path).write_bytes(base64.b64decode(data))
    guard.unlink()
    print(f"put back {', '.join(info['files'])}: a break check of {info['break']} was cut short", file=sys.stderr)


class applied:
    """The break written into the seam's code for the time of the block, then the code put back."""

    def __init__(self, seam_dir: Path, br: dict):
        self.seam_dir, self.br = seam_dir, br

    def __enter__(self):
        originals, texts = break_texts(self.br)
        guard = self.seam_dir / GUARD
        guard.write_text(json.dumps({"break": self.br["id"], "files": {
            str(p): base64.b64encode(data).decode("ascii") for p, data in originals.items()}}), encoding="utf-8")
        self.originals = originals
        for path, text in texts.items():
            path.write_bytes(text.encode("utf-8"))
        return self

    def __exit__(self, *exc):
        for path, data in self.originals.items():
            path.write_bytes(data)
        (self.seam_dir / GUARD).unlink(missing_ok=True)
        return False


def sign_p(losses: int, gains: int) -> float:
    """One-sided sign test: probability of at least `losses` of the flips going one way by chance."""
    n = losses + gains
    if n == 0:
        return 1.0
    return sum(math.comb(n, i) for i in range(losses, n + 1)) / 2 ** n


def check_breaks(seam_dir: Path, cases: list[dict], bars: list[dict], system, grader, args, chosen_id: str) -> int:
    breaks = [json.loads(line) for line in (seam_dir / "breaks.jsonl").read_text(encoding="utf-8").splitlines()
              if line.strip()]
    chosen = breaks if chosen_id == "all" else [b for b in breaks if b["id"] == chosen_id]
    if not chosen:
        sys.exit(f"no break {chosen_id}")
    for line in (b["line"] for b in bars):
        kinds = {b["kind"] for b in breaks if quotes(b["line"], line)}
        if kinds != {"instruction", "context"}:
            print(f"free line \"{line}\" lacks a break of a kind: has {sorted(kinds)}", file=sys.stderr)
    caught = 0
    for br in chosen:
        mine = cases_of(br["line"], cases)
        before = {r["id"]: r for r in run_all(mine, system, grader, args.k, args.workers, seam_dir)}
        passing = sum(r["passed"] for r in before.values())
        with applied(seam_dir, br):
            after = {r["id"]: r for r in run_all(mine, system, grader, args.k, args.workers, seam_dir)}
        losses = [i for i in before if before[i]["passed"] and not after[i]["passed"]]
        gains = [i for i in before if not before[i]["passed"] and after[i]["passed"]]
        p = sign_p(len(losses), len(gains))
        if passing < MIN_PASSING:
            status = "short"
        elif p < BREAK_P:
            status = "caught"
            caught += 1
        else:
            status = "missed"
        print(f"break {br['id']} ({br['kind']}, \"{br['line']}\"): {status}; "
              f"{len(losses)} pass to fail, {len(gains)} fail to pass, p={p:.3f}; "
              f"{passing} of {len(mine)} passing as it is ({br.get('what', '')})")
    print(f"breaks caught: {caught} of {len(chosen)}")
    return 0 if caught == len(chosen) else 1


# ---------- main ----------

def main() -> int:
    parser = argparse.ArgumentParser(description="Run one seam's eval set.")
    parser.add_argument("seam", nargs="?")
    parser.add_argument("--agree-budget", type=float, metavar="DOLLARS")
    parser.add_argument("--break", dest="break_id", metavar="ID|all")
    parser.add_argument("--k", type=int, default=5, help="runs per case; the majority decides")
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()

    if args.agree_budget is not None:
        if not args.seam:
            sys.exit("name the seam: --agree-budget <dollars> <seam>")
        seam_dir = EVALS / args.seam
        spending = read_spending(seam_dir)
        spending["budget"] = args.agree_budget
        (seam_dir / "spending.json").write_text(json.dumps(spending, indent=1), encoding="utf-8")
        print(f"budget ${args.agree_budget:.2f} agreed; spent ${spending.get('spent', 0.0):.4f}", file=sys.stderr)
        return 0

    seam_dir = EVALS / args.seam
    put_back(seam_dir)
    cases = load_cases(seam_dir / "cases.jsonl")
    bars = read_bars(seam_dir)
    problems = check_bars(bars, cases)
    if problems:
        sys.exit("the set is not finished:\n  " + "\n  ".join(problems))
    system = load_module(seam_dir / "system.py", "system")
    grader = load_module(seam_dir / "grader.py", "grader")

    try:
        if args.break_id:
            return check_breaks(seam_dir, cases, bars, system, grader, args, args.break_id)

        results = run_all(cases, system, grader, args.k, args.workers, seam_dir)
    except Stop as stop:
        print(f"stopped: {stop}", file=sys.stderr)
        return 2

    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    below = 0
    for bar in bars:
        mine = [r for r in results if any(c["id"] == r["id"] for c in cases_of(bar["line"], cases))]
        score = sum(r["passed"] for r in mine) / len(mine)
        mark = "  <- below its bar" if score < bar["bar"] - 1e-9 else ""
        below += bool(mark)
        print(f"  {score:.2f}  bar {bar['bar']:.2f}  {bar['line']} ({sum(r['passed'] for r in mine)}/{len(mine)})"
              f"{mark}", file=sys.stderr)
    for r in results:
        for err in r["errors"]:
            print(f"  {r['id']}: {err}", file=sys.stderr)
    spent = read_spending(seam_dir).get("spent", 0.0)
    print(f"spent ${spent:.4f} of ${read_spending(seam_dir).get('budget', 0.0):.2f}", file=sys.stderr)
    return 1 if below else 0


if __name__ == "__main__":
    sys.exit(main())
