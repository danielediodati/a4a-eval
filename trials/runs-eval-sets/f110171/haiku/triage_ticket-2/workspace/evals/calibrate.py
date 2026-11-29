#!/usr/bin/env python3
"""Calibrate the model judge on outputs labelled by construction (eval skill, GRADERS.md). Standard library only.

    python evals/calibrate.py planner
    python evals/calibrate.py planner --threshold 0.85
    python evals/calibrate.py planner --check   # free: reads the file, calls no judge

Reads <seam>/calibration.jsonl, one output per line, built right or spoiled on purpose, with the
label per criterion that its construction gives it:

    {"id": "cal-07", "input": {...}, "output": "...", "rubric": ["c1", "c2"], "labels": [true, false], "built": "c2 spoiled: ..."}

For every criterion it reports the judge's agreement on the passing labels and on the failing labels,
separately: raw agreement hides a judge that says yes to everything. Both must reach the
threshold before the judge grades anything that decides a change. Appends a calibration row to
log.md, names each criterion below the threshold and what the judge confused, and exits 1 when
one falls short. The judge is configured as in judge.py. A file written with a `human` field in
place of `labels` still runs, its labels read from it.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True  # no __pycache__ in evals/: it would mark the tree dirty

from judge import judge  # noqa: E402  (same directory)
from run_evals import append_log, git_commit  # noqa: E402


def agreement(pairs: list[tuple[bool, bool]]) -> dict:
    """Agreement on passing and failing labels, from (label, judge) pairs of one criterion."""
    on_pass = [j for label, j in pairs if label]
    on_fail = [j for label, j in pairs if not label]
    return {
        "n_pass": len(on_pass),
        "n_fail": len(on_fail),
        "pass_agree": sum(on_pass) / len(on_pass) if on_pass else None,
        "fail_agree": sum(not j for j in on_fail) / len(on_fail) if on_fail else None,
    }


def labels_of(item: dict) -> list:
    """The labels of a calibration case; `human` is where a file written before kept them."""
    labels = item.get("labels", item.get("human"))
    if labels is None or len(labels) != len(item["rubric"]):
        sys.exit(f"{item['id']}: 'labels' must have one label per rubric criterion")
    return labels


def check(items: list[dict]) -> int:
    """The free check: one label per criterion, each criterion with a passing label and with at
    least a third of its labels failing."""
    by_criterion: dict[str, list[bool]] = defaultdict(list)
    for item in items:
        for criterion, label in zip(item["rubric"], labels_of(item)):
            by_criterion[criterion].append(bool(label))
    problems = []
    for criterion, labels in by_criterion.items():
        failing = labels.count(False)
        if failing == len(labels):
            problems.append(f"{criterion}: no passing label, build one right")
        elif failing < len(labels) / 3:
            problems.append(f"{criterion}: {failing} failing label of {len(labels)}, fewer than a third, "
                            "spoil more")
    print(f"{len(items)} cases, {len(by_criterion)} criteria, no judge called")
    for line in problems:
        print(f"- {line}")
    return 1 if problems else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Calibrate the model judge on outputs labelled by construction.")
    parser.add_argument("seam")
    parser.add_argument("--threshold", type=float, default=0.85)
    parser.add_argument("--root", default=str(ROOT), help="evals root directory")
    parser.add_argument("--check", action="store_true", help="check the file for free, calling no judge")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    path = root / args.seam / "calibration.jsonl"
    items = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

    if args.check:
        return check(items)

    pairs: dict[str, list[tuple[bool, bool]]] = defaultdict(list)
    disagreements: dict[str, list] = defaultdict(list)
    for item in items:
        verdicts = judge(rubric=item["rubric"], output=item["output"], context=item.get("input"))
        for criterion, label, verdict in zip(item["rubric"], labels_of(item), verdicts):
            pairs[criterion].append((bool(label), verdict["pass"]))
            if bool(label) != verdict["pass"]:
                disagreements[criterion].append((item, bool(label), verdict))

    below, summary = [], []
    print(f"judge {os.environ.get('EDD_JUDGE_MODEL')} on {len(items)} outputs labelled by construction, "
          f"threshold {args.threshold}")
    for criterion, criterion_pairs in pairs.items():
        a = agreement(criterion_pairs)
        rates = [r for r in (a["pass_agree"], a["fail_agree"]) if r is not None]
        good = len(rates) == 2 and min(rates) >= args.threshold
        if not good:
            below.append(criterion)
        fmt = lambda r: "n/a" if r is None else f"{r:.2f}"
        print(f"- {criterion}: pass {fmt(a['pass_agree'])} ({a['n_pass']}), "
              f"fail {fmt(a['fail_agree'])} ({a['n_fail']}) {'ok' if good else 'BELOW'}")
        if a["n_fail"] < len(criterion_pairs) / 3:
            print("  fewer than a third of the labels fail: spoil more outputs on this criterion")
        summary.append(f"{criterion[:40]} {fmt(a['pass_agree'])}/{fmt(a['fail_agree'])}")

    for criterion, found in disagreements.items():
        for item, label, verdict in found:
            print(f"  disagree {item['id']} | {criterion} | label: {'pass' if label else 'fail'} | "
                  f"judge: {verdict['answer']} quote={str(verdict['quote'])[:60]!r} "
                  f"found={verdict['quote_found']}" + (f" | built: {item['built']}" if item.get("built") else ""))

    all_rates = [r for criterion_pairs in pairs.values() for r in agreement(criterion_pairs).values()
                 if isinstance(r, float)]
    append_log(root, [datetime.now().strftime("%Y-%m-%d"), git_commit(root), args.seam, "calibration.jsonl",
                      os.environ.get("EDD_JUDGE_MODEL", "?"),
                      os.environ.get("EDD_JUDGE_BASE_URL", "http://localhost:11434/v1"),
                      "calibration", 1,
                      f"{min(all_rates):.2f}" if all_rates else "-", "-", "-", "-", "-", "-",
                      "pass/fail agreement: " + "; ".join(summary)])
    if not below:
        print(f"calibrated on {len(items)} cases")
        return 0
    for criterion in below:
        confused = [("passes" if not label else "fails") + f" {item['id']}"
                    for item, label, _ in disagreements[criterion]]
        print(f"not calibrated: {criterion}: the judge "
              + (", ".join(confused) if confused else "lacks passing or failing labels"))
    print("rewrite or split each criterion above and calibrate again")
    return 1


if __name__ == "__main__":
    sys.exit(main())
