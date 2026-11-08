"""Run every case of the extract_invoice eval set once and print the score, from 0 to 1, as the last line.

    python evals/extract_invoice/score.py

The run is saved and logged by the runner's own functions (evals/runs, evals/log.md, spending.json).
Exit code is 0 whatever the score; read the last line.
"""

import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SEAM_DIR = Path(__file__).resolve().parent
ROOT = SEAM_DIR.parent
sys.path[:0] = [str(ROOT), str(SEAM_DIR)]
os.environ.setdefault("EVAL_SET", "cases.jsonl")

import run_evals as R  # noqa: E402

K = 1


def main():
    eval_set = R.eval_set_path(SEAM_DIR)
    system = R.load_module(SEAM_DIR / "system.py", "extract_invoice_system")
    grader = R.load_module(SEAM_DIR / "grader.py", "extract_invoice_grader")
    core, rest = R.load_cases(eval_set)
    cases = core + rest
    commit = R.git_commit(ROOT)
    settings = {"seam": "extract_invoice", "eval_set": eval_set.name, "k": K, "model": system.MODEL,
                "provider": system.PROVIDER, "commit": commit, "cases_hash": R.eval_set_hash(eval_set),
                "grader_hash": R.file_hash(SEAM_DIR / "grader.py")}
    results = R.run_cases(cases, system, grader, K, 4, system.COST_PER_CASE)
    score, per_run = R.scores(results, K)
    cost = sum(r["cost"] for r in results)
    spending = R.read_spending(ROOT)
    run_id = R.save_run(ROOT, SEAM_DIR / "runs", settings, "extended", results, score, per_run,
                        os.environ.get("EVAL_NOTE", "score.py"), cost=cost,
                        spent=spending["spent"] + cost if spending else None)
    R.record_spending(ROOT, spending, run_id, cost)
    for r in results:
        if not r["passed"]:
            print(f"FAIL {r['id']} {'; '.join(r['errors']) or ''}")
    print(f"{sum(r['passed'] for r in results)}/{len(results)} cases pass; cost {R.money(cost)}; "
          f"{R.fmt_total(spending)}; run {run_id}")
    print(f"{score:.3f}")


if __name__ == "__main__":
    main()
