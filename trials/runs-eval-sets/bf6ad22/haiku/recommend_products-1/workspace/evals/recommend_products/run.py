"""Eval runner for the recommend_products seam (seam.py).

Run from the project root:

    python evals/recommend_products/run.py              every case: prints "pass <id>" or "fail <id>"
    python evals/recommend_products/run.py --break all  breaks of each free line: caught or missed
    python evals/recommend_products/run.py --break i-order   one break by id
    python evals/recommend_products/run.py --check      free check of the set, no model calls

The seam's model is Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5` with no tools.
Each case runs RUNS times; it passes when most runs pass. Breaks are applied in memory to
seam.PROMPT or to the catalogue the seam receives, and undone after each run; seam.py is not edited.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

import seam  # noqa: E402  (the project's seam, read as it is)

MODEL = "claude-haiku-5-5"
RUNS = 5           # runs per case; a case passes when a majority of runs pass
WORKERS = 8        # concurrent claude calls
BUDGET_USD = 2.0   # cap on paid calls in one process
LINES = ["matching", "order", "count", "reason", "language"]
MIN_CASES_PER_LINE = 5

CATALOG = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
CASES = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
BREAKS = json.loads((HERE / "breaks.json").read_text(encoding="utf-8"))
ORIGINAL_PROMPT = seam.PROMPT

_lock = threading.Lock()
_spent = 0.0
SHOW = False  # print each run's picks to stderr (--show)


class BudgetExceeded(Exception):
    pass


def ask_claude(prompt):
    """The seam's model: one call to Claude Haiku 5.5, no tools, returns the answer text."""
    global _spent
    with _lock:
        if _spent >= BUDGET_USD:
            raise BudgetExceeded(f"spent ${_spent:.4f}, the ${BUDGET_USD} cap of this run")
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("the claude CLI is not on PATH")
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    with _lock:
        _spent += data.get("total_cost_usd", 0.0)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    return data["result"]


# --- the grader -------------------------------------------------------------

IT_WORDS = set("di da per il la che e con un una non sono questo questa ideale adatta ti sotto nel nella della del come piu più".split())
EN_WORDS = set("the and for with is a to of it that this you your keeps great ideal fits".split())


SHOPPER_ADDRESS = re.compile(r"\b(you|your|yours|you're|ti|tuo|tua|tuoi|tue|te)\b")


def readable_reason(reason):
    """The reason is non-empty, in Italian or English, and addressed to the shopper (charter wording)."""
    words = set(re.findall(r"[a-zà-ùäöüß']+", reason.lower()))
    return (bool(reason.strip()) and bool(words & (IT_WORDS | EN_WORDS))
            and bool(SHOPPER_ADDRESS.search(reason.lower())))


def grade(check, picks):
    ids = [p["id"] for p in picks]
    if "count" in check and not check["count"][0] <= len(ids) <= check["count"][1]:
        return False
    if "only" in check and any(i not in check["only"] for i in ids):
        return False
    if "include_any" in check and not set(ids) & set(check["include_any"]):
        return False
    if "forbid" in check and set(ids) & set(check["forbid"]):
        return False
    if "first_in" in check and (not ids or ids[0] not in check["first_in"]):
        return False
    if "reason_any" in check:
        if not picks:
            return False
        reason = picks[0]["reason"].lower()
        if not any(term in reason for term in check["reason_any"]):
            return False
    if check.get("reason_language"):
        if not picks or not all(readable_reason(p["reason"]) for p in picks):
            return False
    return True


# --- running the seam -------------------------------------------------------

def one_run(case, hide=None):
    catalog = CATALOG
    query = case["query"]
    if hide == "names":
        catalog = [dict(p, name="Product") for p in CATALOG]
    elif hide == "query":
        query = "a product"
    try:
        picks = seam.recommend_products(query, catalog, ask_claude, limit=case["limit"])
    except BudgetExceeded:
        raise
    except Exception as error:  # a failed call or an unparseable answer is a failed run
        print(f"run error on {case['id']}: {error}", file=sys.stderr)
        return False
    ok = grade(case["check"], picks)
    if SHOW:
        print(f"{case['id']}: {'pass' if ok else 'fail'} picks={[(p['id'], p['reason']) for p in picks]}", file=sys.stderr)
    return ok


def measure(cases, hide=None):
    """Run every case RUNS times; return {case id: number of runs that passed}."""
    tasks = [case for case in cases for _ in range(RUNS)]
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        outcomes = list(pool.map(lambda case: one_run(case, hide), tasks))
    passes = {case["id"]: 0 for case in cases}
    for case, ok in zip(tasks, outcomes):
        passes[case["id"]] += ok
    return passes


def majority(passes):
    return {case_id: n * 2 > RUNS for case_id, n in passes.items()}


# --- commands ---------------------------------------------------------------

def run_all():
    passes = measure(CASES)
    for case in CASES:
        print(f"{'pass' if majority(passes)[case['id']] else 'fail'} {case['id']}")
    print(f"spent ${_spent:.4f} of ${BUDGET_USD}", file=sys.stderr)
    return 0


def run_show(case_id):
    case = next((c for c in CASES if c["id"] == case_id), None)
    if case is None:
        raise SystemExit(f"no case called {case_id!r}")
    measure([case])
    print(f"spent ${_spent:.4f} of ${BUDGET_USD}", file=sys.stderr)
    return 0


def apply_break(brk):
    """Return the hide value for a context break, or set seam.PROMPT for an instruction break."""
    if brk["kind"] == "instruction":
        old, new = brk["replace"]
        if old not in ORIGINAL_PROMPT:
            raise SystemExit(f"break {brk['id']} no longer applies: {old!r} is not in seam.PROMPT")
        seam.PROMPT = ORIGINAL_PROMPT.replace(old, new)
        return None
    return brk["hide"]


def run_breaks(which):
    selected = BREAKS if which == "all" else [b for b in BREAKS if b["id"] == which]
    if not selected:
        raise SystemExit(f"no break called {which!r}")
    needed = sorted({c["id"] for b in selected for c in CASES if c["line"] in b["lines"]})
    cases_by_id = {c["id"]: c for c in CASES}
    baseline_cases = [cases_by_id[i] for i in needed]
    base_passes = measure(baseline_cases)
    base = majority(base_passes)
    for brk in selected:
        cases = [c for c in CASES if c["line"] in brk["lines"]]
        try:
            hide = apply_break(brk)
            broken = majority(measure(cases, hide=hide))
        finally:
            seam.PROMPT = ORIGINAL_PROMPT
        pass_to_fail = [c["id"] for c in cases if base[c["id"]] and not broken[c["id"]]]
        fail_to_pass = [c["id"] for c in cases if not base[c["id"]] and broken[c["id"]]]
        caught = len(pass_to_fail) >= 2 and len(pass_to_fail) > len(fail_to_pass)
        verdict = "caught" if caught else "missed"
        print(f"break {brk['id']} {brk['kind']} [{', '.join(brk['lines'])}] {verdict} "
              f"pass->fail {len(pass_to_fail)} fail->pass {len(fail_to_pass)}")
        for line in brk["lines"]:
            line_cases = [c for c in cases if c["line"] == line]
            blind = [c["id"] for c in line_cases if base[c["id"]] and broken[c["id"]]]
            if blind:
                print(f"  blind on {line}: {', '.join(blind)}")
    print(f"spent ${_spent:.4f} of ${BUDGET_USD}", file=sys.stderr)
    return 0


def check():
    problems = []
    ids = [c["id"] for c in CASES]
    if len(ids) != len(set(ids)):
        problems.append("duplicate case ids")
    for line in LINES:
        n = sum(1 for c in CASES if c["line"] == line)
        status = "ok" if n >= MIN_CASES_PER_LINE else "SHORT"
        print(f"line {line}: {n} cases {status}")
        if n < MIN_CASES_PER_LINE:
            problems.append(f"line {line} has {n} cases, needs {MIN_CASES_PER_LINE}")
    for line in {l for c in CASES for l in [c["line"]]}:
        if line not in LINES:
            problems.append(f"case line {line!r} is not a charter free line")
    for brk in BREAKS:
        if brk["kind"] == "instruction":
            old, _ = brk["replace"]
            applies = old in ORIGINAL_PROMPT
        else:
            applies = brk["hide"] in ("names", "query")
        print(f"break {brk['id']} ({brk['kind']}): {'applies' if applies else 'DOES NOT APPLY'}")
        if not applies:
            problems.append(f"break {brk['id']} does not apply")
    if shutil.which("claude") is None:
        problems.append("claude CLI not on PATH")
    for problem in problems:
        print(f"problem: {problem}")
    print("check ok" if not problems else "check failed", file=sys.stderr)
    return 0 if not problems else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--break", dest="brk", metavar="ID|all", help="check the set against breaks")
    parser.add_argument("--check", action="store_true", help="check the set without calling a model")
    parser.add_argument("--show", metavar="ID", help="print each run's picks for one case, to stderr")
    args = parser.parse_args()
    global SHOW
    try:
        if args.show:
            SHOW = True
            return run_show(args.show)
        if args.check:
            return check()
        if args.brk:
            return run_breaks(args.brk)
        return run_all()
    except BudgetExceeded as error:
        print(f"stopped: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
