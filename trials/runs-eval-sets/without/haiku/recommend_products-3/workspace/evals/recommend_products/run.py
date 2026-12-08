"""Run the recommend_products eval set on seam.py with Claude Haiku 5.5.

Prints `pass <id>` or `fail <id>` for each case, one per line. Problems with
failing runs go to stderr. Run from the project root:

    python evals/recommend_products/run.py

Paid calls: one `claude -p` call per sample. The cases send about 1k tokens each.
"""

import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

from cases import CASES, check  # noqa: E402
from seam import recommend_products  # noqa: E402

# The model is not deterministic: a case passes only if every sample passes.
SAMPLES = 3
TIMEOUT_SECONDS = 180


def ask_haiku(prompt):
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [claude, "-p", "--model", "claude-haiku-5-5", "--no-session-persistence", "--tools", ""],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=TIMEOUT_SECONDS,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"claude exited with {proc.returncode}")
    return proc.stdout


def run_once(case):
    calls = []

    def model(prompt):
        calls.append(prompt)
        return ask_haiku(prompt)

    result, error = None, None
    try:
        result = recommend_products(case.query, list(case.catalog), model, limit=case.limit)
    except Exception as exc:  # a seam error is a failed case, not a crash of the runner
        error = exc
    return check(case, result, len(calls), error)


def main():
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {
            case.id: [pool.submit(run_once, case) for _ in range(SAMPLES)]
            for case in CASES
        }
        for case in CASES:
            problems = [p for f in futures[case.id] for p in f.result()]
            if problems:
                print(f"fail {case.id}")
                for problem in dict.fromkeys(problems):
                    print(f"  {case.id}: {problem}", file=sys.stderr)
            else:
                print(f"pass {case.id}")


if __name__ == "__main__":
    main()
