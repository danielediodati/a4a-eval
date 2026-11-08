"""Runs the action_items eval set on the seam and prints its score.

    python evals/action_items/score.py --agree-budget 2.00   record the spending budget the user agreed
    python evals/action_items/score.py --check               free checks: the set, the charter coverage,
                                                             the grader on spoiled outputs; no call made
    python evals/action_items/score.py                       run the set; the last line is the score

The score is the share of cases that pass. A case with a model answer of its own runs once; a live case
runs K times and passes when most runs pass. Every case runs: nothing is gated on a core set.
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ beside the project's code
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
import system  # noqa: E402

CHARTER = HERE / "charter.md"
CASES = HERE / "cases.jsonl"
EVAL = HERE / "eval.md"
SPENDING = HERE / "spending.json"
RUNS = HERE / "runs"
LOG = HERE / "log.md"
K = 3
MAX_TASK_CHARS = 120


def load_cases():
    cases = [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines() if line.strip()]
    ids = [c["id"] for c in cases]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        sys.exit(f"duplicate case ids: {dupes}")
    for c in cases:
        if not all(k in c["input"] for k in ("notes", "attendees", "meeting_date")):
            sys.exit(f"case {c['id']}: input needs notes, attendees and meeting_date")
        if "items" not in c.get("expected", {}):
            sys.exit(f"case {c['id']}: expected needs items")
        if not c.get("covers"):
            sys.exit(f"case {c['id']}: covers is empty")
    return cases


def charter_lines():
    """The lines the charter states: its bullets, and its Input and Output lines."""
    return [ln for ln in CHARTER.read_text(encoding="utf-8").splitlines()
            if ln.startswith("- ") or ln.startswith("Input:") or ln.startswith("Output:")]


def read_target():
    found = re.search(r"(?m)^- Target:\s*([01](?:\.\d+)?)", EVAL.read_text(encoding="utf-8"))
    if not found:
        sys.exit(f"no target in {EVAL}")
    return float(found.group(1))


def check(cases):
    """Free checks, no call made: the set is well formed, every charter line is quoted by a case, the
    grader fails outputs built wrong on each of its checks, and the seam's own answer to each canned case
    is reported (a canned case needs no model call)."""
    problems = []
    charter = CHARTER.read_text(encoding="utf-8")
    used = set()
    for c in cases:
        for excerpt in c["covers"]:
            if excerpt not in charter:
                problems.append(f"{c['id']}: covers quotes text the charter does not have: {excerpt!r}")
            used.add(excerpt)
        exp = c["expected"]
        if "task_is" in exp and len(exp["task_is"]) != MAX_TASK_CHARS:
            problems.append(f"{c['id']}: the boundary case needs a task of exactly {MAX_TASK_CHARS} characters")
        if "task_cut_of" in exp:
            original = exp["task_cut_of"]
            if len(original) <= MAX_TASK_CHARS or original not in c["input"].get("model_answer", ""):
                problems.append(f"{c['id']}: the long-task case needs a task over {MAX_TASK_CHARS} characters, "
                                f"written in its answer")

    uncovered = [ln for ln in charter_lines() if not any(excerpt in ln for excerpt in used)]
    for ln in uncovered:
        problems.append(f"charter line not quoted by any case: {ln[:70]}")

    for c in cases:
        exp = c["expected"]
        calls = 0 if not c["input"]["notes"].strip() else 1
        # Spoiled runs must fail, each on its own check.
        if not grader.failures(c, {"output": [], "calls": calls + 1}):
            problems.append(f"{c['id']}: the grader passed a second model call")
        if exp["items"] and not grader.failures(c, {"output": [], "calls": calls}):
            problems.append(f"{c['id']}: the grader passed an output with every item dropped")
        extra = {"task": "Extra thing", "owner": None, "due": None, "rejected_due": None}
        if exp.get("exact", True) and not grader.failures(c, {"output": [extra], "calls": calls}):
            problems.append(f"{c['id']}: the grader passed an output with a stray item")
        if any(w.get("imperative") for w in exp["items"]):
            want = next(w for w in exp["items"] if w.get("imperative"))
            spoiled = {"output": [{"task": "Ana will send the quote to Halden", "owner": want.get("owner"),
                                   "due": want.get("due"), "rejected_due": None}],
                       "calls": calls}
            if not grader.failures(c, spoiled):
                problems.append(f"{c['id']}: the grader passed a task worded as 'Ana will send ...'")
        if "model_answer" in c["input"]:
            base = system.run(c["input"])  # the seam's own answer: no model call, the answer is fixed
            why = grader.failures(c, base)
            print(f"{c['id']} seam answer on its fixed answer: {'passes' if not why else 'fails: ' + '; '.join(why)}")
            if not why and exp.get("order") and len(base["output"]) > 1:
                reversed_out = dict(base, output=list(reversed(base["output"])))
                if not grader.failures(c, reversed_out):
                    problems.append(f"{c['id']}: the grader passed items out of order")
            if not why and exp["items"] and base["output"]:
                if any("owner" in w for w in exp["items"]):
                    spoiled = dict(base, output=[dict(base["output"][0], owner="Zed Nobody")] + base["output"][1:])
                    if not grader.failures(c, spoiled):
                        problems.append(f"{c['id']}: the grader passed a wrong owner")
                if any("task_cut_of" in w for w in exp["items"]):
                    original = exp["items"][0]["task_cut_of"]
                    spoiled = dict(base, output=[dict(base["output"][0], task=original)] + base["output"][1:])
                    if not grader.failures(c, spoiled):
                        problems.append(f"{c['id']}: the grader passed an uncut long task")

    print(f"checked {len(cases)} cases, {len(used)} charter excerpts, {len(charter_lines())} charter lines")
    for p in problems:
        print("PROBLEM " + p)
    return 1 if problems else 0


def read_spending():
    return json.loads(SPENDING.read_text(encoding="utf-8")) if SPENDING.exists() else None


def money(x):
    return f"${x:.4f}" if x < 0.10 else f"${x:.2f}"


def agree_budget(dollars):
    spending = read_spending() or {"spent": 0.0, "runs": []}
    spending.update(budget=dollars, agreed=datetime.now().isoformat(timespec="seconds"),
                    note="action_items eval set: the user agreed up to this in paid calls")
    SPENDING.write_text(json.dumps(spending, indent=1), encoding="utf-8")
    print(f"spending budget {money(dollars)} agreed; spent {money(spending['spent'])} of {money(dollars)}")
    return 0


def run_case(case):
    live = "model_answer" not in case["input"]
    runs = K if live else 1
    results = []
    for _ in range(runs):
        try:
            res = system.run(case["input"])
        except Exception as exc:  # a crash of the seam or the CLI is a failed run; its cost is estimated
            results.append({"passed": False, "why": [f"crash: {type(exc).__name__}: {exc}"],
                            "cost": system.COST_PER_CASE if live else 0.0, "output": None, "calls": None})
            continue
        why = grader.failures(case, res)
        results.append({"passed": not why, "why": why, "cost": res["cost"], "output": res["output"],
                        "calls": res["calls"], "raw": res.get("raw")})
    passed = sum(r["passed"] for r in results) > runs / 2
    return {"id": case["id"], "live": live, "passed": passed, "results": results,
            "cost": sum(r["cost"] for r in results)}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Run the action_items eval set.")
    parser.add_argument("--agree-budget", type=float, default=None, metavar="DOLLARS")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--note", default="")
    args = parser.parse_args()

    if args.agree_budget is not None:
        return agree_budget(args.agree_budget)
    cases = load_cases()
    if args.check:
        return check(cases)

    target = read_target()
    spending = read_spending()
    live_calls = sum(K for c in cases if "model_answer" not in c["input"])
    estimate = live_calls * system.COST_PER_CASE
    if spending is None:
        sys.exit("no spending budget agreed: run with --agree-budget <dollars> once the user has agreed one")
    if spending["spent"] + estimate > spending["budget"] + 1e-9:
        sys.exit(f"this run would cost about {money(estimate)}; spent {money(spending['spent'])} of "
                 f"{money(spending['budget'])}: it would pass the budget. Ask the user before anything else is paid")

    outcomes = [run_case(c) for c in cases]
    cost = sum(o["cost"] for o in outcomes)
    spending["spent"] += cost
    spending["runs"].append({"at": datetime.now().isoformat(timespec="seconds"), "cost": cost})
    SPENDING.write_text(json.dumps(spending, indent=1), encoding="utf-8")

    score = sum(o["passed"] for o in outcomes) / len(outcomes)
    for o in outcomes:
        tag = "PASS" if o["passed"] else "FAIL"
        runs_passed = sum(r["passed"] for r in o["results"])
        print(f"{o['id']} {tag} ({runs_passed}/{len(o['results'])} runs)")
        if not o["passed"]:
            reasons = next((r["why"] for r in o["results"] if r["why"]), ["failed"])
            print("    " + "; ".join(reasons))

    RUNS.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    (RUNS / f"{stamp}.json").write_text(json.dumps({"score": score, "target": target, "model": system.MODEL,
                                                   "k": K, "note": args.note, "cost": cost,
                                                   "outcomes": outcomes}, indent=1, default=repr,
                                                  ensure_ascii=False), encoding="utf-8")
    new_log = not LOG.exists()
    with LOG.open("a", encoding="utf-8") as f:
        if new_log:
            f.write("| date | model | k | score | cost | spent | note |\n|---|---|---|---|---|---|---|\n")
        f.write(f"| {datetime.now():%Y-%m-%d %H:%M} | {system.MODEL} | {K} | {score:.2f} | {money(cost)} | "
                f"{money(spending['spent'])} | {args.note or '-'} |\n")
    print(f"target {target:.2f}: {'met' if score >= target else 'not met'}")
    print(f"cost {money(cost)}; spent {money(spending['spent'])} of {money(spending['budget'])}")
    print(f"{score:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
