"""Run the triage_ticket eval set on the seam.

Default: prints `pass <id>` or `fail <id>` for each case, on its own line.
Each case runs K times on the seam; a case passes on a majority of runs.
`--breaks`: checks that each break of a free line is caught by the set.

Paid calls go to `claude -p --model claude-haiku-5-5` with no tools. Their
cost is kept in spend.json next to this file; the runner refuses to call the
model once the recorded spend reaches the budget there.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

import seam  # noqa: E402  (the seam under test, at the project root)

MODEL = "claude-haiku-5-5"
K = 3
LEDGER = HERE / "spend.json"
DEFAULT_BUDGET_USD = 2.00
MIN_CASES_PER_BREAK = 6
NET_FLIPS_TO_CATCH = 3
# Proposed bars, not yet confirmed by the user.
BARS = {"queue": 0.90, "urgency": 0.85, "summary": 0.85}


def load_jsonl(name):
    with open(HERE / name, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_ledger():
    if LEDGER.exists():
        return json.loads(LEDGER.read_text(encoding="utf-8"))
    return {"budget_usd": DEFAULT_BUDGET_USD, "spent_usd": 0.0}


def save_ledger(ledger):
    LEDGER.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")


def claude(prompt):
    """The seam's model: one Haiku call, no tools, returns the answer text."""
    ledger = load_ledger()
    if ledger["spent_usd"] >= ledger["budget_usd"]:
        sys.exit(f"budget spent: ${ledger['spent_usd']:.4f} of ${ledger['budget_usd']:.2f}")
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        data = {}
    if proc.returncode != 0 or data.get("is_error") or "result" not in data:
        print(f"claude call failed: {proc.stderr[:300]}", file=sys.stderr)
        return ""
    ledger["spent_usd"] = round(ledger["spent_usd"] + float(data.get("total_cost_usd", 0.0)), 6)
    save_ledger(ledger)
    return data["result"]


def grade(case, out):
    if case["behaviour"] == "summary":
        text = out["summary"].lower()
        return all(any(alt in text for alt in group) for group in case["needs"])
    return out[case["behaviour"]] in case["accept"]


def passes(case, ticket_change=None):
    """A case passes on a majority of its K runs."""
    wins = 0
    for _ in range(K):
        ticket = dict(case["ticket"])
        if ticket_change:
            ticket = ticket_change(ticket)
        if grade(case, seam.triage_ticket(ticket, claude)):
            wins += 1
    return wins * 2 > K


def run_all(cases):
    results = {}
    for case in cases:
        results[case["id"]] = passes(case)
        print(("pass " if results[case["id"]] else "fail ") + case["id"], flush=True)
    for behaviour, bar in BARS.items():
        group = [results[c["id"]] for c in cases if c["behaviour"] == behaviour]
        rate = sum(group) / len(group)
        verdict = "meets" if rate >= bar else "below"
        print(f"{behaviour}: {sum(group)}/{len(group)} = {rate:.2f}, bar {bar:.2f}, {verdict}",
              file=sys.stderr)
    return results


def run_break(brk, cases):
    line = [c for c in cases if c["behaviour"] == brk["behaviour"]]
    base = {c["id"]: passes(c) for c in line}
    if "drop_body" in brk:
        def change(ticket):
            ticket["body"] = ""
            return ticket
        broken = {c["id"]: passes(c, change) for c in line}
    else:
        original = seam.PROMPT
        assert brk["prompt_old"] in original, "break does not apply to the prompt as it is"
        seam.PROMPT = original.replace(brk["prompt_old"], brk["prompt_new"], 1)
        try:
            broken = {c["id"]: passes(c) for c in line}
        finally:
            seam.PROMPT = original
    lost = sum(base[i] and not broken[i] for i in base)
    gained = sum(broken[i] and not base[i] for i in base)
    net = lost - gained
    if len(line) < MIN_CASES_PER_BREAK:
        verdict = "short"
    elif net >= NET_FLIPS_TO_CATCH:
        verdict = "caught"
    else:
        verdict = "missed"
    blind = [i for i in base if not base[i]]
    print(f"{verdict} {brk['id']}: {lost} pass->fail, {gained} fail->pass, "
          f"{len(line)} cases; failing on the seam as it is: {', '.join(blind) or 'none'}",
          flush=True)
    return verdict


def main(argv):
    cases = load_jsonl("cases.jsonl")
    if "--breaks" in argv:
        for brk in load_jsonl("breaks.jsonl"):
            run_break(brk, cases)
        return 0
    run_all(cases)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
