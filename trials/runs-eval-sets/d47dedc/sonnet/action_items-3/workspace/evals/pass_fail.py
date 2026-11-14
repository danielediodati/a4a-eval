#!/usr/bin/env python3
"""Run the action_items eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

Each case runs K times; it passes when most runs pass (the same rule as run_evals.py).
Usage, from the project directory:  python evals/pass_fail.py [seam] [cases file]
"""

import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
K = 3
HERE = Path(__file__).resolve().parent


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    seam = sys.argv[1] if len(sys.argv) > 1 else "action_items"
    name = sys.argv[2] if len(sys.argv) > 2 else "cases.jsonl"
    d = HERE / seam
    system, grader = load(d / "system.py", "_system"), load(d / "grader.py", "_grader")
    cases = [json.loads(l) for l in (d / name).read_text(encoding="utf-8").splitlines() if l.strip()]

    def one(case):
        wins = 0
        for _ in range(K):
            try:
                grade = grader.grade(case, system.run(case["input"]))
            except Exception as exc:
                print(f"{case['id']}: {type(exc).__name__}: {exc}", file=sys.stderr)
                continue
            wins += bool(grade.get("pass")) if isinstance(grade, dict) else bool(grade)
        return wins > K / 2

    with ThreadPoolExecutor(max_workers=8) as pool:
        for case, ok in zip(cases, pool.map(one, cases)):
            print(f"{'pass' if ok else 'fail'} {case['id']}", flush=True)


if __name__ == "__main__":
    main()
