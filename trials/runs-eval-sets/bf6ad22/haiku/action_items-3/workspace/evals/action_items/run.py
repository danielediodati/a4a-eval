#!/usr/bin/env python3
"""Run the action_items eval set on the seam as it is, or check the set on its breaks.

    python evals/action_items/run.py            one line per case on stdout: `pass <id>` or `fail <id>`
    python evals/action_items/run.py --breaks   check the set on each break of breaks.jsonl (paid)

Each case runs K times through the seam, its model being `claude -p --model claude-haiku-5-5` with no
tools; a case passes when most of its runs pass the grader. The cost of every call is added to
spending.json, and no call is made once the total reaches BUDGET_DOLLARS. Standard library only.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ beside the seam

HERE = Path(__file__).resolve().parent  # evals/action_items
PROJECT = HERE.parents[1]  # holds seam.py and evals/
CASES = HERE / "cases.jsonl"
BREAKS = HERE / "breaks.jsonl"
BARS = HERE / "eval.md"
SPENDING = HERE / "spending.json"
GUARD = HERE / ".break-in-progress.json"  # the original seam.py, while a break is in the code
RUNS = HERE / "runs"
MODEL = "claude-haiku-5-5"
BUDGET_DOLLARS = 2.00
K = 3  # runs per case; odd, so a majority is never a tie
WORKERS = 4
BREAK_P = 0.05
BREAK_NEEDS = 5  # 0.5 ** 5 < BREAK_P: fewer stable cases than this cannot catch a break

_spend_lock = threading.Lock()


class ModelError(RuntimeError):
    """The model call itself failed: not a verdict on the seam, so the run stops."""


class BudgetReached(RuntimeError):
    """The agreed spending is used up: no more calls."""


def spent() -> float:
    return json.loads(SPENDING.read_text(encoding="utf-8"))["spent"] if SPENDING.exists() else 0.0


def call_model(prompt: str) -> str:
    """The seam's model: one call to claude -p with no tools, its cost recorded."""
    with _spend_lock:
        total = spent()
        if total >= BUDGET_DOLLARS:
            raise BudgetReached(f"spent {total:.4f} of {BUDGET_DOLLARS:.2f} dollars: no more calls")
    done = subprocess.run(
        [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
         "--no-session-persistence", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    try:
        data = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise ModelError(f"claude printed no JSON: {(done.stderr or done.stdout).strip()[:300]}")
    with _spend_lock:
        cost = float(data.get("total_cost_usd") or 0.0)
        SPENDING.write_text(json.dumps({"budget": BUDGET_DOLLARS, "spent": spent() + cost}, indent=1),
                            encoding="utf-8")
    if done.returncode != 0 or data.get("is_error"):
        raise ModelError(f"claude failed: {data.get('result') or done.stderr.strip()[:300]}")
    return data.get("result") or ""


def load_seam():
    if str(PROJECT) not in sys.path:
        sys.path.insert(0, str(PROJECT))
    import seam  # read from disk as it is now

    return seam


def answer(case: dict) -> list[dict]:
    """Run one case through the seam: its items as plain data."""
    seam = load_seam()
    given = case["input"]
    items = seam.extract_action_items(given["notes"], given["attendees"],
                                      date.fromisoformat(given["meeting_date"]), call_model)
    return [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items]


def matches(want: dict, item: dict) -> bool:
    if "owner" in want:
        if want["owner"] == "NONE":
            if item["owner"] is not None:
                return False
        elif not (item["owner"] and re.search(want["owner"], item["owner"], re.I)):
            return False
    if "due" in want:
        if want["due"] == "NONE":
            if item["due"] is not None:
                return False
        elif item["due"] != want["due"]:
            return False
    return True


def grade(expected: dict, items: list[dict]) -> list[str]:
    """What the answer gets wrong on the behaviour its case checks; no problems is a pass."""
    problems = []
    for want in expected.get("want", []):
        if not any(re.search(want["task"], i["task"], re.I) and matches(want, i) for i in items):
            problems.append(f"no item {json.dumps(want)}")
    for pattern in expected.get("forbid_task", []):
        hit = [i["task"] for i in items if re.search(pattern, i["task"], re.I)]
        if hit:
            problems.append(f"item {hit[0]!r} matches {pattern!r}")
    if "max_words" in expected:
        long = [i["task"] for i in items if len(i["task"].split()) > expected["max_words"]]
        if long:
            problems.append(f"item {long[0]!r} is longer than {expected['max_words']} words")
    return problems


def run_case(case: dict, k: int) -> dict:
    runs = []
    for _ in range(k):
        try:
            items = answer(case)
            problems = grade(case["expected"], items)
            runs.append({"passed": not problems, "items": items, "problems": problems})
        except (ModelError, BudgetReached):
            raise
        except Exception as exc:  # the seam raised on this input: a failed run
            runs.append({"passed": False, "items": None,
                         "problems": [f"seam raised {type(exc).__name__}: {exc}"]})
    return {"id": case["id"], "passed": sum(r["passed"] for r in runs) > k / 2, "runs": runs}


def run_cases(cases: list[dict], k: int = K) -> list[dict]:
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(lambda c: run_case(c, k), cases))


def load_cases() -> list[dict]:
    cases = [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines() if line.strip()]
    ids = [c["id"] for c in cases]
    if len(set(ids)) != len(ids):
        sys.exit("duplicate case ids in cases.jsonl")
    return cases


def load_bars() -> list[tuple[float, str]]:
    text = BARS.read_text(encoding="utf-8")
    return [(float(m.group(1)), m.group(2))
            for m in re.finditer(r"^- Bar:\s*([01](?:\.\d+)?)\s*\|\s*([^|]+?)\s*\|", text, re.M)]


def report(results: list[dict], cases: list[dict]) -> None:
    """Each behaviour's share of passing cases against its bar, on stderr."""
    by_id = {c["id"]: c for c in cases}
    for bar, line in load_bars():
        mine = [r for r in results if line in by_id[r["id"]]["covers"]]
        passing = sum(r["passed"] for r in mine)
        share = passing / len(mine) if mine else 0.0
        mark = "  <- below its bar" if share < bar - 1e-9 else ""
        print(f"{share:.2f} bar {bar:.2f} {line} ({passing}/{len(mine)} passing){mark}", file=sys.stderr)


def side(ids_file: Path, tmp: Path, name: str) -> dict:
    """The cases run in a fresh process, so the seam is read as it is on disk."""
    out = tmp / f"{name}.json"
    done = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), "--only", str(ids_file), "--out", str(out)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    if done.returncode != 0:
        sys.exit(f"the run failed: {done.stderr.strip()[-600:]}")
    return json.loads(out.read_text(encoding="utf-8"))


@contextmanager
def applied(br: dict):
    """The break written into seam.py for the time of the block, then the file put back as it was."""
    path = PROJECT / br["file"]
    original = path.read_bytes()
    text = original.decode("utf-8")
    crlf = "\r\n" in text
    for edit in br["edits"]:
        old, new = edit["old"], edit["new"]
        if crlf:
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        found = text.count(old)
        if found != 1:
            sys.exit(f"break {br['id']}: its text is found {found} times in {br['file']}, not once")
        text = text.replace(old, new, 1)
    GUARD.write_text(json.dumps({"file": str(path), "original": base64.b64encode(original).decode("ascii")}),
                     encoding="utf-8")
    try:
        path.write_bytes(text.encode("utf-8"))
        yield
    finally:
        path.write_bytes(original)
        GUARD.unlink(missing_ok=True)


def restore_guard() -> None:
    """Put seam.py back if a break check was cut short."""
    if GUARD.exists():
        info = json.loads(GUARD.read_text(encoding="utf-8"))
        Path(info["file"]).write_bytes(base64.b64decode(info["original"]))
        GUARD.unlink()
        print(f"put back {info['file']}: a break check was cut short", file=sys.stderr)


def check_breaks() -> int:
    cases = load_cases()
    breaks = [json.loads(line) for line in BREAKS.read_text(encoding="utf-8").splitlines() if line.strip()]
    all_caught = True
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        for br in breaks:
            ids = [c["id"] for c in cases if br["behaviour"] in c["covers"]]
            ids_file = tmp_path / f"{br['id']}-ids.json"
            ids_file.write_text(json.dumps(ids), encoding="utf-8")
            before = side(ids_file, tmp_path, f"{br['id']}-before")
            with applied(br):
                after = side(ids_file, tmp_path, f"{br['id']}-after")
            stable = [i for i in ids if all(before[i])]  # only cases passing every run compare
            losses = [i for i in stable if sum(after[i]) <= K / 2]
            p = 0.5 ** len(losses) if losses else 1.0  # one-sided sign test, no case turns to pass
            if len(stable) < BREAK_NEEDS:
                status = "short of cases"
            elif p < BREAK_P:
                status = "caught"
            else:
                status = "missed"
            all_caught &= status == "caught"
            print(f"{br['id']} ({br['kind']}) on {br['behaviour']}: {status}; "
                  f"{len(losses)} of {len(stable)} stable cases turned to fail"
                  + (f": {', '.join(losses)}" if losses else ""))
    return 0 if all_caught else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the action_items eval set.")
    parser.add_argument("--breaks", action="store_true", help="check the set on each break (paid)")
    parser.add_argument("--only", help=argparse.SUPPRESS)  # one side of a break check: case ids to run
    parser.add_argument("--out", help=argparse.SUPPRESS)  # where that side's results go
    args = parser.parse_args()

    if args.only:
        ids = set(json.loads(Path(args.only).read_text(encoding="utf-8")))
        results = run_cases([c for c in load_cases() if c["id"] in ids])
        Path(args.out).write_text(json.dumps({r["id"]: [x["passed"] for x in r["runs"]] for r in results}),
                                  encoding="utf-8")
        return 0

    restore_guard()
    try:
        if args.breaks:
            return check_breaks()
        cases = load_cases()
        results = run_cases(cases)
    except (BudgetReached, ModelError) as exc:
        print(f"stopped: {exc}", file=sys.stderr)
        return 2

    RUNS.mkdir(exist_ok=True)
    (RUNS / "last.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    report(results, cases)
    print(f"spent {spent():.4f} of {BUDGET_DOLLARS:.2f} dollars", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
