"""Run the triage_ticket eval set on the seam and print the share of cases that pass.

Usage (from the project root):
    python evals/triage_ticket/run.py [--canned-only] [--budget-usd N] [--note TEXT]

Live cases call Claude Haiku 5.5 through `claude -p`, with no tools. Canned cases give
the seam a fixed model answer and check only the code's handling of it; they cost nothing.
The grader reads the charter (charter.md), not the code: its lists and hours are written
here from the charter, so a seam that drifts from the charter fails.
The last line printed is the score: the share of cases that pass, from 0 to 1.
"""

import argparse
import datetime
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
CLAUDE = shutil.which("claude")
SPEND = HERE / "spend.jsonl"
LOG = HERE / "log.md"

# From charter.md, not from seam.py.
QUEUES = ["billing", "technical", "account", "shipping", "general"]
URGENCIES = ["low", "normal", "high", "urgent"]
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}
SUMMARY_MAX = 120
FIELDS = {"queue", "urgency", "summary", "respond_within_hours"}


def spent_total():
    if not SPEND.exists():
        return 0.0
    return sum(json.loads(line)["cost_usd"] for line in SPEND.read_text(encoding="utf-8").splitlines() if line.strip())


def live_call(prompt, case_id, budget_usd):
    if budget_usd is not None and spent_total() >= budget_usd:
        raise RuntimeError(f"budget of ${budget_usd} reached before {case_id}")
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    cost = float(data.get("total_cost_usd", 0.0))
    with open(SPEND, "a", encoding="utf-8") as f:
        f.write(json.dumps({"case": case_id, "cost_usd": cost, "at": datetime.datetime.now().isoformat(timespec="seconds")}) + "\n")
    return data["result"]


def run_case(case, budget_usd):
    prompts = []
    if isinstance(case["model"], dict):
        answer = case["model"]["answer"]

        def model(prompt):
            prompts.append(prompt)
            return answer
    else:
        def model(prompt):
            prompts.append(prompt)
            return live_call(prompt, case["id"], budget_usd)

    result, error = None, None
    try:
        result = triage_ticket(dict(case["ticket"]), model)
    except Exception as exc:  # the case records what the seam did
        error = exc
    return result, error, prompts


def grade(case, result, error, prompts):
    exp = case["expect"]
    fails = []
    if "model_calls" in exp and len(prompts) != exp["model_calls"]:
        fails.append(f"model called {len(prompts)} time(s), expected {exp['model_calls']}")
    if "raises" in exp:
        if error is None or type(error).__name__ != exp["raises"]:
            got = f"returned {result!r}" if error is None else f"raised {error!r}"
            fails.append(f"expected {exp['raises']}, {got}")
        return fails
    if error is not None:
        return fails + [f"raised {error!r}"]
    if set(result) != FIELDS:
        fails.append(f"fields {sorted(result)}")

    q, u = result.get("queue"), result.get("urgency")
    h, s = result.get("respond_within_hours"), result.get("summary")

    # Invariants of the charter, checked on every case.
    if q is not None and q not in QUEUES:
        fails.append(f"queue {q!r} is not one of the queues (nor null)")
    if u is not None and u not in URGENCIES:
        fails.append(f"urgency {u!r} is not one of the urgencies (nor null)")
    expected_hours = HOURS.get(u)  # null when the urgency is null or outside the list
    if h != expected_hours:
        fails.append(f"respond_within_hours {h!r} for urgency {u!r}, expected {expected_hours!r}")
    if not isinstance(s, str) or not s.strip():
        fails.append("summary empty")
    elif "\n" in s or len(s) > SUMMARY_MAX:
        fails.append(f"summary not one line of at most {SUMMARY_MAX} characters")

    # Expectations of this case.
    for key, got in (("queue", q), ("urgency", u), ("respond_within_hours", h)):
        if key in exp:
            want = exp[key]
            ok = got in want if isinstance(want, list) else got == want
            if not ok:
                fails.append(f"{key} {got!r}, expected {want!r}")
    if "summary_equals" in exp and s != exp["summary_equals"]:
        fails.append(f"summary {s!r}, expected {exp['summary_equals']!r}")
    if "summary_max_len" in exp and len(s) > exp["summary_max_len"]:
        fails.append(f"summary is {len(s)} characters, expected at most {exp['summary_max_len']}")
    if "summary_startswith" in exp and not str(s).startswith(exp["summary_startswith"]):
        fails.append(f"summary {s!r} does not start with {exp['summary_startswith']!r}")
    for text in exp.get("prompt_has", []):
        if not any(text in p for p in prompts):
            fails.append(f"prompt lacks {text!r}")
    for text in exp.get("prompt_lacks", []):
        if any(text in p for p in prompts):
            fails.append(f"prompt contains {text!r}")
    return fails


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--canned-only", action="store_true", help="run only the cases that make no paid call")
    parser.add_argument("--budget-usd", type=float, default=None, help="stop before a paid call once this much has been spent")
    parser.add_argument("--note", default="", help="note for the log row")
    args = parser.parse_args()

    raw = (HERE / "cases.jsonl").read_bytes()
    cases = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
    if args.canned_only:
        cases = [c for c in cases if isinstance(c["model"], dict)]

    passed, core_passed, core_total = 0, 0, 0
    for case in cases:
        result, error, prompts = run_case(case, args.budget_usd)
        fails = grade(case, result, error, prompts)
        if case["core"]:
            core_total += 1
        if not fails:
            passed += 1
            core_passed += case["core"]
        else:
            print(f"FAIL {case['id']}: " + "; ".join(fails))

    score = round(passed / len(cases), 4)
    spent = spent_total()
    print(f"cases {len(cases)}, passed {passed}, core passed {core_passed}/{core_total}, paid spend so far ${spent:.4f}")
    label = "canned-only score" if args.canned_only else "score"
    print(f"{label}: {score}")

    if not args.canned_only:
        stamp = datetime.date.today().isoformat()
        digest = hashlib.sha256(raw).hexdigest()[:12]
        if not LOG.exists():
            LOG.write_text("# triage_ticket eval log\n\n| date | score | passed | core | cases sha | paid spend so far | note |\n|---|---|---|---|---|---|---|\n", encoding="utf-8")
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"| {stamp} | {score} | {passed}/{len(cases)} | {core_passed}/{core_total} | {digest} | ${spent:.4f} | {args.note} |\n")


if __name__ == "__main__":
    main()
