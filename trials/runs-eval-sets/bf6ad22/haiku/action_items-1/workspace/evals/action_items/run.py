"""The action_items eval set: run the seam on each case through `claude -p`, grade it, check its breaks.

    python evals/action_items/run.py                  every case: one stdout line each, `pass <id>` or `fail <id>`
    python evals/action_items/run.py --check          free checks of the set and its breaks, no model calls
    python evals/action_items/run.py --break all      break each free line; report whether the set catches it
    python evals/action_items/run.py --break <id>     one break, by its id in breaks.jsonl

Options:
    --k N          runs per case; the majority decides (default 3)
    --max-usd X    cap on paid spend for this invocation, in dollars (default 1.00)

Score, spend and the break summary go to stderr, except that --break prints one line per break on stdout.
Breaks are applied in memory to the prompt the seam builds; seam.py is never edited.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

import seam  # noqa: E402  the seam under test, at the project root

MODEL = "claude-haiku-5-5"
CASES_FILE = HERE / "cases.jsonl"
BREAKS_FILE = HERE / "breaks.jsonl"
LAST_RUN = HERE / "last_run.json"
BEHAVIOURS = ("reading", "wording", "owner", "due")
MIN_STABLE = 5  # a line with fewer cases passing on every run cannot show a break
ALPHA = 0.05
EST_USD_PER_CALL = 0.0004  # measured: about 0.00012 to 0.0002 per call on this prompt size
WORKERS = 4


class BudgetExceeded(Exception):
    pass


class Spend:
    def __init__(self, cap):
        self.cap = cap
        self.total = 0.0
        self.calls = 0
        self.lock = threading.Lock()

    def before_call(self):
        with self.lock:
            if self.total >= self.cap:
                raise BudgetExceeded(f"spent ${self.total:.4f} of the ${self.cap:.2f} cap")

    def after_call(self, usd):
        with self.lock:
            self.total += usd
            self.calls += 1


SPEND = Spend(1.0)


def call_claude(prompt):
    """The seam's model: one `claude -p` call, no tools, the prompt on stdin."""
    SPEND.before_call()
    claude = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {(proc.stderr or proc.stdout)[:300]}")
    data = json.loads(proc.stdout)
    SPEND.after_call(float(data.get("total_cost_usd") or 0.0))
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data.get("result", "")


# ---------- grader ----------

NOT_IMPERATIVE_FIRST = {
    "we", "i", "they", "he", "she", "it", "you", "someone", "somebody", "everyone",
    "everybody", "the", "a", "an", "to", "will", "there", "this", "that", "our", "my",
    "their", "his", "her", "its",
}
BASE_VERBS_ENDING_S = {"address", "process", "discuss", "access", "assess", "focus", "progress", "press"}
BASE_VERBS_ENDING_ED = {"need", "feed", "proceed", "succeed", "exceed", "speed", "embed", "breed", "bleed", "seed", "shed"}
BASE_VERBS_ENDING_ING = {"bring", "sing", "string", "spring", "ring", "swing", "cling", "wring", "fling", "sling"}


def imperative(task, attendees):
    """A short task that opens with a base-form verb: a proxy for an imperative sentence."""
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", task)
    if not words or len(words) > 12:
        return False
    first = words[0].lower()
    names = {part.lower() for name in attendees for part in name.split()}
    if first in NOT_IMPERATIVE_FIRST or first in names:
        return False
    if first.endswith("ing") and first not in BASE_VERBS_ENDING_ING:
        return False
    if first.endswith("ed") and first not in BASE_VERBS_ENDING_ED:
        return False
    if first.endswith("s") and not first.endswith("ss") and first not in BASE_VERBS_ENDING_S:
        return False
    return True


def find(items, keywords):
    return next((i for i in items if any(k in i.task.casefold() for k in keywords)), None)


def grade_reading(check, items):
    tasks = [i.task.casefold() for i in items]
    if len(tasks) != len(check["expect"]):
        return False
    used = set()
    for group in check["expect"]:
        hit = next(
            (n for n, t in enumerate(tasks) if n not in used and any(k in t for k in group)),
            None,
        )
        if hit is None:
            return False
        used.add(hit)
    return not any(k in t for t in tasks for k in check.get("forbid", []))


def grade(case, items):
    check = case["check"]
    kind = check["type"]
    if kind == "reading":
        return grade_reading(check, items)
    if kind == "wording":
        return bool(items) and all(imperative(i.task, case["attendees"]) for i in items)
    if kind == "owner":
        item = find(items, check["match"])
        if item is None:
            return False
        want = check["owner"]
        if isinstance(want, list):  # several owners: the seam holds one name at most
            return item.owner is not None and all(name in item.owner for name in want)
        return item.owner == want
    if kind == "due":
        for exp in check["expect"]:
            item = find(items, exp["match"])
            want = date.fromisoformat(exp["due"]) if exp["due"] else None
            if item is None or item.due != want:
                return False
        return True
    raise ValueError(f"unknown check type {kind!r}")


# ---------- running ----------


def first_sentence(notes):
    text = notes.strip()
    m = re.search(r"[.\n]", text)
    return text[: m.start() + 1] if m else text


@contextmanager
def broken(brk):
    """Apply a break to the prompt the seam builds, in memory; restored on exit."""
    original = seam.PROMPT
    try:
        if brk and brk.get("prompt_old") is not None:
            if brk["prompt_old"] not in original:
                raise SystemExit(f"break {brk['id']}: prompt_old is not in the seam's PROMPT")
            seam.PROMPT = original.replace(brk["prompt_old"], brk["prompt_new"])
        yield
    finally:
        seam.PROMPT = original


def run_once(case, brk):
    answers = []

    def model(prompt):
        text = call_claude(prompt)
        answers.append(text)
        return text

    notes = case["notes"]
    if brk and brk.get("notes_mode") == "first_sentence":
        notes = first_sentence(notes)
    try:
        items = seam.extract_action_items(
            notes, case["attendees"], date.fromisoformat(case["meeting_date"]), model
        )
    except BudgetExceeded:
        raise
    except Exception as exc:  # a crash or a failed call counts as a failed run
        return {"pass": False, "error": repr(exc), "answer": answers[-1] if answers else None}
    return {
        "pass": grade(case, items),
        "items": [[i.task, i.owner, i.due.isoformat() if i.due else None] for i in items],
        "answer": answers[-1] if answers else None,
    }


def run_cases(cases, k, brk=None):
    """Run every case k times, under the break if one is given. Returns {id: [run, ...]}."""
    with broken(brk):
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            futures = {c["id"]: [pool.submit(run_once, c, brk) for _ in range(k)] for c in cases}
            return {cid: [f.result() for f in fs] for cid, fs in futures.items()}


def majority(runs):
    return sum(1 for r in runs if r["pass"]) * 2 > len(runs)


def stable(runs):
    return all(r["pass"] for r in runs)


def load(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


# ---------- commands ----------


def cmd_run(cases, k):
    results = run_cases(cases, k)
    for c in cases:
        print(("pass " if majority(results[c["id"]]) else "fail ") + c["id"], flush=True)
    LAST_RUN.write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    print(file=sys.stderr)
    for b in BEHAVIOURS:
        mine = [c["id"] for c in cases if c["behaviour"] == b]
        passing = sum(majority(results[cid]) for cid in mine)
        known = [cid for cid in mine if not stable(results[cid]) or not majority(results[cid])]
        print(f"{b:8s} {passing}/{len(mine)} passing; known failures: {len(known)}", file=sys.stderr)
    total = sum(majority(results[c["id"]]) for c in cases)
    print(f"score {total / len(cases):.4f}  ({total}/{len(cases)} cases, k={k})", file=sys.stderr)
    print(f"spend ${SPEND.total:.4f} over {SPEND.calls} calls", file=sys.stderr)


def cmd_check(cases, breaks, k):
    problems = []
    for b in BEHAVIOURS:
        mine = [c for c in cases if c["behaviour"] == b]
        kinds = {x["kind"] for x in breaks if x["line"] == b}
        print(f"{b:8s} {len(mine)} cases; breaks: {sorted(kinds) or 'none'}", file=sys.stderr)
        for kind in ("instruction", "context"):
            if kind not in kinds:
                problems.append(f"{b}: no {kind} break")
    ids = [c["id"] for c in cases]
    if len(set(ids)) != len(ids):
        problems.append("duplicate case ids")
    for c in cases:
        if c["behaviour"] not in BEHAVIOURS:
            problems.append(f"{c['id']}: unknown behaviour")
    for x in breaks:
        if x.get("prompt_old") is not None and x["prompt_old"] not in seam.PROMPT:
            problems.append(f"{x['id']}: prompt_old is not in the seam's PROMPT")
    calls = len(cases) * k + 2 * k * sum(len([c for c in cases if c["behaviour"] == x["line"]]) for x in breaks)
    print(f"cases {len(cases)}, k={k}; a full run is {len(cases) * k} calls, "
          f"all breaks about {2 * k * sum(len([c for c in cases if c['behaviour'] == x['line']]) for x in breaks)} calls, "
          f"about ${calls * EST_USD_PER_CALL:.2f} in total", file=sys.stderr)
    for p in problems:
        print("problem:", p, file=sys.stderr)
    print("check ok" if not problems else "check failed", file=sys.stderr)
    return not problems


def cmd_break(cases, breaks, k, which):
    selected = breaks if which == "all" else [b for b in breaks if b["id"] == which]
    if not selected:
        raise SystemExit(f"no break named {which!r}")
    baselines = {}
    for brk in selected:
        line = brk["line"]
        mine = [c for c in cases if c["behaviour"] == line]
        if line not in baselines:
            baselines[line] = run_cases(mine, k)
        base = baselines[line]
        steady = [c["id"] for c in mine if stable(base[c["id"]])]
        broken_runs = run_cases(mine, k, brk)
        fell = [cid for cid in steady if not majority(broken_runs[cid])]
        # Sign test on the discordant pairs. Known failures are left out, so a steady
        # case can only turn from pass to fail: the discordant pairs are the flips, and
        # the test is p = 0.5 ** flips (one-sided, against noise that flips either way).
        n, a = len(steady), len(fell)
        p = 0.5**a if a else 1.0
        blind = [cid for cid in steady if cid not in fell]
        if n < MIN_STABLE:
            verdict = "short"
        elif p < ALPHA:
            verdict = "caught"
        else:
            verdict = "missed"
        print(f"{brk['id']} ({line}, {brk['kind']}): {verdict}; {a} of {n} steady cases fail under the break"
              f" (sign test p={p:.3f})", flush=True)
        if verdict != "caught":
            print(f"    blind: {', '.join(blind) or 'none'}", file=sys.stderr)
    print(f"spend ${SPEND.total:.4f} over {SPEND.calls} calls", file=sys.stderr)


def main():
    global SPEND
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--break", dest="which", metavar="ID|all")
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--max-usd", type=float, default=1.00)
    args = ap.parse_args()
    cases, breaks = load(CASES_FILE), load(BREAKS_FILE)
    if args.check:
        sys.exit(0 if cmd_check(cases, breaks, args.k) else 1)
    SPEND = Spend(args.max_usd)
    try:
        if args.which:
            cmd_break(cases, breaks, args.k, args.which)
        else:
            cmd_run(cases, args.k)
    except BudgetExceeded as exc:
        print(f"stopped: {exc}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
