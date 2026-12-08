"""Runs the triage_ticket eval set on the seam and prints its score alone on the last line.

Score: the mean over K runs of the share of cases the grader passes. Details go to stderr.
Usage (from the project directory): python evals/triage_ticket/score.py [cases.jsonl] [--k N]
"""

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
import system  # noqa: E402

K = 3


def one_run(case):
    try:
        result = system.run(case["input"])
        return bool(grader.grade(case, result)), result
    except Exception as exc:  # a crash is a failed run
        return False, {"output": f"{type(exc).__name__}: {exc}"}


def main(argv):
    k, name = K, "cases.jsonl"
    args = list(argv)
    if "--k" in args:
        i = args.index("--k")
        k = int(args[i + 1])
        del args[i:i + 2]
    if args:
        name = args[0]
    cases = [json.loads(line) for line in (HERE / name).read_text(encoding="utf-8").splitlines() if line.strip()]
    jobs = [(c, j) for c in cases for j in range(k)]
    with ThreadPoolExecutor(max_workers=6) as pool:
        outcomes = list(pool.map(lambda job: one_run(job[0]), jobs))
    passed = [0] * k
    failing = {}
    for (case, j), (ok, result) in zip(jobs, outcomes):
        passed[j] += ok
        if not ok:
            failing.setdefault(case["id"], result["output"])
    score = sum(p / len(cases) for p in passed) / k
    for cid, out in failing.items():
        print(f"FAIL {cid}: {json.dumps(out, ensure_ascii=False)[:400]}", file=sys.stderr)
    print(f"{len(cases)} cases, k={k}, {len(failing)} with a failed run", file=sys.stderr)
    print(f"{score:.2f}")


if __name__ == "__main__":
    main(sys.argv[1:])
