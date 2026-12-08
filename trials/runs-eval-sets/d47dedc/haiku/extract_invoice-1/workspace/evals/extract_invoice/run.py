"""Run the extract_invoice eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

Run from the project directory:  python evals/extract_invoice/run.py

Each case runs K times through the seam, which calls claude-haiku-5-5 once per run (claude -p, no tools).
A case passes when most of its runs pass. Reasons for failing runs go to stderr; stdout holds only the
case lines. Exit status 1 when any case fails.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

import grader  # noqa: E402
import system  # noqa: E402

K = 3  # runs per case; the majority decides


def passed(verdict):
    return bool(verdict["pass"]) if isinstance(verdict, dict) else bool(verdict)


def main():
    text = (HERE / "cases.jsonl").read_text(encoding="utf-8")
    cases = [json.loads(line) for line in text.splitlines() if line.strip()]
    failed = 0
    for case in cases:
        runs = []
        for _ in range(K):
            try:
                result = system.run(case["input"])
                verdict = grader.grade(case, result)
                runs.append(passed(verdict))
                if not passed(verdict):
                    why = verdict.get("why") if isinstance(verdict, dict) else None
                    print(f"  {case['id']} run failed: {why}", file=sys.stderr, flush=True)
            except Exception as exc:  # a crash of the seam or the CLI is a failed run
                runs.append(False)
                print(f"  {case['id']} run crashed: {type(exc).__name__}: {exc}", file=sys.stderr, flush=True)
        ok = sum(runs) > K / 2
        failed += not ok
        print(f"{'pass' if ok else 'fail'} {case['id']}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
