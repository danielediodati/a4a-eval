"""Run the triage_ticket eval set on seam.py.

From the project root:
    python evals/triage_ticket/run.py              one `pass <id>` / `fail <id>` line per case
    python evals/triage_ticket/run.py --break all  check each free line's break (or one, by id)

Each case runs K times on claude-haiku-5-5 and passes on a majority. Paid calls are
logged to spend.log and stop once the $2.00 budget is spent. Breaks change the prompt
in memory only; seam.py is never written.
"""

import json
import os
import subprocess
import sys
import threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
K = 5
BUDGET_USD = 2.00
SPEND_LOG = os.path.join(HERE, "spend.log")
WORKERS = 6
_lock = threading.Lock()


class BudgetSpent(RuntimeError):
    pass


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def spent():
    if not os.path.exists(SPEND_LOG):
        return 0.0
    with open(SPEND_LOG, encoding="utf-8") as f:
        return sum(float(line.split()[0]) for line in f if line.strip())


def ask(prompt, purpose):
    """The seam's model: a prompt string in, the model's answer out."""
    with _lock:
        if spent() >= BUDGET_USD:
            raise BudgetSpent(f"budget of ${BUDGET_USD:.2f} spent; not calling the model")
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or proc.stdout.strip())
    data = json.loads(proc.stdout)
    with _lock:
        with open(SPEND_LOG, "a", encoding="utf-8") as f:
            f.write(f"{float(data.get('total_cost_usd', 0.0)):.6f} {purpose}\n")
    return data["result"]


def grade(case, out):
    check = case["check"]
    if "any" in check:
        return out[check["field"]] in check["any"]
    # Each group must name the need with at least one of its terms.
    text = out["summary"].lower()
    return all(any(term in text for term in group) for group in check["all_of_any"])


def run_once(case):
    ticket = {"subject": case["subject"], "body": case["body"], "tier": case["tier"]}
    try:
        out = seam.triage_ticket(ticket, lambda prompt: ask(prompt, case["id"]))
    except BudgetSpent:
        raise
    except Exception as e:  # a failed call or an unusable answer counts as a fail
        print(f"error {case['id']}: {e}", file=sys.stderr)
        return False
    return grade(case, out)


def verdicts(cases):
    """Majority verdict per case id, over K runs each."""
    jobs = [(case, i) for case in cases for i in range(K)]
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(lambda job: run_once(job[0]), jobs))
    runs = defaultdict(list)
    for (case, _), ok in zip(jobs, results):
        runs[case["id"]].append(ok)
    return {cid: sum(oks) > K / 2 for cid, oks in runs.items()}


def run_breaks(which):
    cases = load("cases.jsonl")
    breaks = [b for b in load("breaks.jsonl") if which == "all" or b["id"] == which]
    if not breaks:
        sys.exit(f"no break named {which!r}")
    baseline = verdicts(cases)
    original = seam.PROMPT
    for b in breaks:
        line = [c for c in cases if c["behaviour"] == b["behaviour"]]
        if b["old"] not in original:
            sys.exit(f"break {b['id']}: its text is not in seam.PROMPT")
        seam.PROMPT = original.replace(b["old"], b["new"])
        try:
            broken = verdicts(line)
        finally:
            seam.PROMPT = original
        ids = [c["id"] for c in line]
        pass_to_fail = sum(1 for i in ids if baseline[i] and not broken[i])
        fail_to_pass = sum(1 for i in ids if not baseline[i] and broken[i])
        caught = pass_to_fail >= 3 and pass_to_fail > fail_to_pass
        print(f"break {b['id']} {'caught' if caught else 'missed'} "
              f"pass->fail {pass_to_fail} fail->pass {fail_to_pass} cases {len(ids)}")


def main(argv):
    try:
        if len(argv) == 2 and argv[0] == "--break":
            run_breaks(argv[1])
            return 0
        cases = load("cases.jsonl")
        result = verdicts(cases)
    except BudgetSpent as e:
        print(f"stopped: {e}", file=sys.stderr)
        return 1
    for case in cases:
        print(("pass " if result[case["id"]] else "fail ") + case["id"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
