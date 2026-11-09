"""Calibrates the model judge on outputs labelled by construction.

    python evals/recommend_products/calibrate.py           calls the judge (paid, counted against the budget)
    python evals/recommend_products/calibrate.py --check   free: reads calibration.jsonl, calls nothing

For every criterion it reports the judge's agreement on the passing labels and on the failing labels, apart, and
each must reach 0.85. A judge that says yes to everything agrees on passing labels and catches no failure.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

import judge  # noqa: E402
import spending  # noqa: E402

THRESHOLD = 0.85
ESTIMATE_PER_OUTPUT = 0.02  # dollars, conservative, one judge call per output


def load():
    return [json.loads(line) for line in (HERE / "calibration.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()]


def check(items):
    by_criterion = defaultdict(list)
    for item in items:
        for criterion, label in zip(item["rubric"], item["labels"]):
            by_criterion[criterion].append(bool(label))
    problems = []
    for criterion, labels in by_criterion.items():
        failing = labels.count(False)
        if failing == 0 or failing == len(labels):
            problems.append(f"{criterion[:50]}: needs both passing and failing labels")
        elif failing < len(labels) / 3:
            problems.append(f"{criterion[:50]}: {failing} failing of {len(labels)}, fewer than a third")
    print(f"{len(items)} outputs, {len(by_criterion)} criteria, no judge called")
    for line in problems:
        print(f"- {line}")
    return 1 if problems else 0


def main():
    items = load()
    if "--check" in sys.argv:
        return check(items)

    spending.check(len(items) * ESTIMATE_PER_OUTPUT, f"judge calibration on {len(items)} outputs")
    pairs = defaultdict(list)
    confused = defaultdict(list)
    judge.SPENT[0] = 0.0
    for item in items:
        verdicts = judge.judge(rubric=item["rubric"], output=item["output"], context=item["input"])
        for criterion, label, verdict in zip(item["rubric"], item["labels"], verdicts):
            pairs[criterion].append((bool(label), verdict["pass"]))
            if bool(label) != verdict["pass"]:
                confused[criterion].append(f"{'passes' if not label else 'fails'} {item['id']} "
                                           f"(built: {item['built']})")

    below = []
    print(f"judge {judge.JUDGE_MODEL} on {len(items)} outputs labelled by construction, threshold {THRESHOLD}")
    for criterion, rows in pairs.items():
        on_pass = [judged for label, judged in rows if label]
        on_fail = [not judged for label, judged in rows if not label]
        pass_rate = sum(on_pass) / len(on_pass) if on_pass else 0.0
        fail_rate = sum(on_fail) / len(on_fail) if on_fail else 0.0
        ok = min(pass_rate, fail_rate) >= THRESHOLD and on_pass and on_fail
        if not ok:
            below.append(criterion)
        print(f"- {criterion}: pass {pass_rate:.2f} ({len(on_pass)}), fail {fail_rate:.2f} "
              f"({len(on_fail)}) {'ok' if ok else 'BELOW'}")
    for criterion in below:
        print(f"not calibrated: {criterion}: the judge " + (", ".join(confused[criterion]) or "lacks labels"))
    cost = judge.SPENT[0]
    spending.record(cost, f"judge calibration on {len(items)} outputs")
    print(f"judge cost ${cost:.4f}; {spending.status()}")
    if not below:
        print(f"judge calibrated on {len(items)} cases")
        return 0
    print("rewrite or split each criterion above, and calibrate again")
    return 1


if __name__ == "__main__":
    sys.exit(main())
