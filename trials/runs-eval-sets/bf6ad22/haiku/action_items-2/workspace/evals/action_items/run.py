#!/usr/bin/env python3
"""Run the action_items eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

Run from the project root (the directory that holds seam.py):

    python evals/action_items/run.py            # k = 3 runs per case; a case passes on most of them

The seam's model is Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5` with no tools.
Standard library only. Stdout is the pass/fail lines alone; details go to stderr.

Spending: every paid call adds its cost to spending.json, and the runner makes no call once the
total has reached BUDGET dollars. Delete spending.json (or raise BUDGET) to start a new budget.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ beside the seam

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # the project root, holding seam.py
sys.path.insert(0, str(ROOT))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
BUDGET = 2.00  # dollars of paid calls the runner may make in total
SPENDING = HERE / "spending.json"
CASES = HERE / "cases.jsonl"
RUNS = HERE / "runs"

# Verbs an imperative task may open with. The check is on the first word only.
VERBS = {
    "send", "book", "write", "review", "order", "confirm", "draft", "circulate", "update",
    "call", "email", "prepare", "contact", "check", "fix", "sign", "make", "arrange", "find",
    "get", "look", "chase", "reply", "share", "schedule", "organise", "organize", "set",
    "create", "add", "remove", "approve", "finalise", "finalize", "post", "publish", "file",
    "pay", "buy", "cancel", "move", "close", "open", "follow", "ask", "collect", "print",
    "download", "upload", "test", "deploy", "plan", "ship", "invite", "register", "translate",
    "measure", "fix", "clean", "submit", "record", "notify", "message", "phone", "visit",
    "agree", "list", "reserve", "identify", "investigate", "resolve", "close", "start", "finish",
    "chase", "forward", "copy", "label", "rename", "merge", "delete", "install", "replace",
    "flag", "raise", "note", "tell", "inform", "bring", "pick", "track", "research", "compare",
    "discuss", "propose", "attend", "join", "meet", "speak", "present", "ensure", "reach",
    "hire", "build", "design", "implement", "migrate", "investigate", "clarify", "verify",
    "document", "audit", "mention", "support", "provide", "handle", "run", "lead", "own",
}

BUDGET_STOP = "spending budget reached"
_lock = threading.Lock()


class BudgetReached(RuntimeError):
    pass


def spent() -> float:
    return json.loads(SPENDING.read_text(encoding="utf-8"))["spent"] if SPENDING.exists() else 0.0


def claude_model(prompt: str) -> str:
    """The seam's model: one `claude -p` call on Haiku 5.5 with no tools, its cost added to spending.json."""
    with _lock:
        if spent() >= BUDGET:
            raise BudgetReached(f"{BUDGET_STOP}: ${spent():.4f} of ${BUDGET:.2f} spent")
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude printed no JSON (exit {done.returncode}): {(done.stderr or done.stdout).strip()[:300]}")
    with _lock:
        SPENDING.write_text(json.dumps({"spent": spent() + float(reply.get("total_cost_usd") or 0),
                                        "budget": BUDGET, "model": MODEL}, indent=1), encoding="utf-8")
    if reply.get("is_error") or done.returncode != 0:
        raise RuntimeError(f"claude failed: {str(reply.get('result') or done.stderr).strip()[:300]}")
    return reply["result"]


# ---------- grading: the case's expected checks, nothing else ----------

def matches(want: dict, item: dict) -> bool:
    """Whether one output item is the item an `items` entry asks for."""
    if "owner" in want and item["owner"] != want["owner"]:
        return False
    if "owner_has" in want:
        owner = (item["owner"] or "").casefold()
        if not all(word.casefold() in owner for word in want["owner_has"]):
            return False
    if item["due"] != want.get("due"):
        return False
    task = item["task"].casefold()
    return all(word.casefold() in task for word in want.get("task_has", []))


def is_imperative(task: str) -> bool:
    first = re.match(r"[A-Za-z]+", task)
    return bool(first) and first.group(0).casefold() in VERBS


def grade(expected: dict, items: list[dict]) -> tuple[bool, str]:
    problems = []
    if "count" in expected and len(items) != expected["count"]:
        problems.append(f"{len(items)} items, expected {expected['count']}")
    for want in expected.get("items", []):
        if not any(matches(want, item) for item in items):
            problems.append(f"no item matching {want}")
    for word in expected.get("absent", []):
        hit = [i["task"] for i in items if word.casefold() in i["task"].casefold()]
        if hit:
            problems.append(f"an item mentions {word!r}: {hit}")
    if expected.get("wording"):
        bad = [i["task"] for i in items if not is_imperative(i["task"])]
        if bad:
            problems.append(f"not an imperative sentence: {bad}")
    return not problems, "; ".join(problems)


# ---------- running a case ----------

def run_case(case: dict, k: int) -> dict:
    inp = case["input"]
    attendees = inp["attendees"]
    meeting = date.fromisoformat(inp["meeting_date"])
    outcomes, outputs, reasons = [], [], []
    for _ in range(k):
        try:
            found = extract_action_items(inp["notes"], attendees, meeting, claude_model)
            items = [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
                     for i in found]
            ok, why = grade(case["expected"], items)
        except BudgetReached:
            raise
        except Exception as exc:  # a crash of the seam or of the model is a failed run
            items, ok, why = None, False, f"{type(exc).__name__}: {exc}"
        outcomes.append(ok)
        outputs.append(items)
        reasons.append("" if ok else why)
    return {"id": case["id"], "passed": sum(outcomes) > k / 2, "outcomes": outcomes,
            "outputs": outputs, "reasons": reasons}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--k", type=int, default=3, help="runs per case (default 3)")
    ap.add_argument("--workers", type=int, default=6, help="cases run at once (default 6)")
    args = ap.parse_args()

    cases = [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len({c["id"] for c in cases}) != len(cases):
        print("duplicate case ids", file=sys.stderr)
        return 2
    try:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            results = list(pool.map(lambda c: run_case(c, args.k), cases))
    except BudgetReached as exc:
        print(f"stopped: {exc}. Nothing printed: the run is incomplete.", file=sys.stderr)
        return 3

    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")

    RUNS.mkdir(exist_ok=True)
    (RUNS / "last.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    passed = sum(r["passed"] for r in results)
    print(f"{passed}/{len(results)} cases passing (k={args.k}); spent ${spent():.4f} of ${BUDGET:.2f}; "
          f"details in {RUNS / 'last.json'}", file=sys.stderr)
    for r in results:
        if not r["passed"]:
            why = next((w for w in r["reasons"] if w), "failed on most runs")
            print(f"  {r['id']}: {why}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
