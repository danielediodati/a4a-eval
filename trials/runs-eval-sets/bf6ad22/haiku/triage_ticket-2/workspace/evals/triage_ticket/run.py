#!/usr/bin/env python3
"""Eval runner for the triage_ticket seam. Standard library only.

    python evals/triage_ticket/run.py              # the eval set: one "pass <id>" or "fail <id>" line per case
    python evals/triage_ticket/run.py --break all  # does the set catch each break of the seam's prompt?
    python evals/triage_ticket/run.py --break queue-context

Run from the project root, where seam.py is. The seam's model is `claude -p --model claude-haiku-5-5`
with no tools. Each case runs K times and passes on the majority of them. The bars in eval.md are
reported on stderr; the exit status is 1 when a bar is not met or a break is missed. Paid calls stop
at the budget recorded in spending.json.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the project: it would mark the tree dirty

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent  # the project root, holding seam.py
MODEL = "claude-haiku-5-5"
K = 3  # runs per case; a case passes when most of its runs pass
WORKERS = 6
BREAK_NEEDS = 5  # a break is caught when this many cases passing every run turn to fail (sign test, p < 0.05)
SPENDING = HERE / "spending.json"

_lock = threading.Lock()
_state = json.loads(SPENDING.read_text(encoding="utf-8"))  # budget and spent, shared by the threads


class BudgetSpent(Exception):
    pass


def call_model(prompt: str) -> str:
    """The seam's model: one call to claude with no tools. Its cost is recorded before anything else."""
    with _lock:
        if _state["spent"] >= _state["budget"]:
            raise BudgetSpent(f"spent ${_state['spent']:.4f} of ${_state['budget']:.2f}: no more calls")
    done = subprocess.run(
        [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude printed no JSON: {(done.stderr or done.stdout).strip()[:300]}")
    with _lock:
        _state["spent"] += reply.get("total_cost_usd") or 0.0
        SPENDING.write_text(json.dumps(_state, indent=1), encoding="utf-8")
    if done.returncode or reply.get("is_error"):
        raise RuntimeError(str(reply.get("result") or done.stderr).strip()[:300])
    return reply["result"]


def load_seam():
    """The seam as it is on disk now, read fresh each time, so a break written into it is the one read."""
    spec = importlib.util.spec_from_file_location("seam_under_test", ROOT / "seam.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_cases() -> list[dict]:
    lines = (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
    cases = [json.loads(line) for line in lines if line.strip()]
    if len({c["id"] for c in cases}) != len(cases):
        sys.exit("duplicate case ids in cases.jsonl")
    return cases


def grade(case: dict, result: dict) -> bool:
    """Checks only what the case's expected names: one field of the seam's answer."""
    expected = case["expected"]
    if "queue" in expected:
        return result["queue"] == expected["queue"]
    if "urgency" in expected:
        return result["urgency"] == expected["urgency"]
    summary = result["summary"].lower()
    return any(word in summary for word in expected["summary_mentions"])


def run_case(case: dict, seam, k: int = K) -> dict:
    outcomes, outputs = [], []
    for _ in range(k):
        try:
            result = seam.triage_ticket(dict(case["input"]), call_model)
        except BudgetSpent:
            raise
        except Exception as exc:  # the seam crashing on a case is a failed run
            outputs.append(f"{type(exc).__name__}: {exc}")
            outcomes.append(False)
            continue
        outputs.append(result)
        outcomes.append(grade(case, result))
    return {"id": case["id"], "covers": case["covers"], "passed": sum(outcomes) > k / 2,
            "outcomes": outcomes, "outputs": outputs}


def run_cases(cases: list[dict], seam, k: int = K) -> list[dict]:
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(lambda c: run_case(c, seam, k), cases))


def covers(case: dict, line: str) -> bool:
    """Whether a case's covers quote a free line of the charter, whole or by its opening words."""
    free = line.lower()
    return any(entry.strip().lower() in free or free in entry.strip().lower() for entry in case["covers"])


def bars() -> list[tuple[float, str]]:
    text = (HERE / "eval.md").read_text(encoding="utf-8")
    return [(float(m.group(1)), m.group(2).strip())
            for m in re.finditer(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)", text)]


def spent_line() -> str:
    return f"spent ${_state['spent']:.4f} of ${_state['budget']:.2f}"


def run_set() -> int:
    cases = load_cases()
    results = run_cases(cases, load_seam())
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    (HERE / "runs").mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    (HERE / "runs" / f"{stamp}.json").write_text(
        json.dumps({"model": MODEL, "k": K, "results": results, "spent": _state["spent"]}, indent=1, default=repr),
        encoding="utf-8")
    ok = True
    for bar, line in bars():
        mine = [r for r in results if covers(r, line)]
        score = sum(r["passed"] for r in mine) / len(mine) if mine else 0.0
        met = score >= bar - 1e-9
        ok &= met
        print(f"{score:.2f} bar {bar:.2f} {'ok' if met else 'BELOW'} {line} ({len(mine)} cases)", file=sys.stderr)
    print(spent_line(), file=sys.stderr)
    return 0 if ok else 1


@contextmanager
def applied(br: dict):
    """The break written into the seam's files for the block, then the files put back as they were,
    their modification times too."""
    originals, texts = {}, {}
    for edit in br["edits"]:
        path = ROOT / edit["file"]
        if path not in texts:
            originals[path] = (path.read_bytes(), path.stat())
            texts[path] = originals[path][0].decode("utf-8")
        text, old, new = texts[path], edit["old"], edit["new"]
        if text.count(old) != 1 and "\r\n" in text:  # a file with CRLF line endings
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        if text.count(old) != 1:
            raise RuntimeError(f"{br['id']}: the text to replace is found {text.count(old)} times "
                               f"in {edit['file']}, not once")
        texts[path] = text.replace(old, new, 1)
    try:
        for path, text in texts.items():
            path.write_bytes(text.encode("utf-8"))
        yield
    finally:
        for path, (data, st) in originals.items():
            path.write_bytes(data)
            os.utime(path, ns=(st.st_atime_ns, st.st_mtime_ns))


def run_breaks(which: str) -> int:
    cases = load_cases()
    breaks = [json.loads(line) for line in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines()
              if line.strip()]
    chosen = breaks if which == "all" else [b for b in breaks if b["id"] == which]
    if not chosen:
        sys.exit(f"no break {which} in breaks.jsonl")
    baseline, ok = {}, True
    for br in chosen:
        mine = [c for c in cases if covers(c, br["line"])]
        if br["line"] not in baseline:  # the line's cases on the seam as it is, once for its breaks
            baseline[br["line"]] = {r["id"]: r for r in run_cases(mine, load_seam())}
        before = baseline[br["line"]]
        # Only a case passing every run on the seam as it is compares: a case passing on some runs draws again.
        stable = [c for c in mine if all(before[c["id"]]["outcomes"])]
        head = f"{br['id']} ({br['kind']}, \"{br['line']}\"): {br['what']}"
        if len(stable) < BREAK_NEEDS:
            ok = False
            print(f"{head}: short of cases, {len(stable)} pass every run as the seam is, {BREAK_NEEDS} needed")
            continue
        with applied(br):
            after = {r["id"]: r for r in run_cases(stable, load_seam())}
        lost = [c["id"] for c in stable if sum(after[c["id"]]["outcomes"]) <= K / 2]
        crashed = all(isinstance(o, str) for r in after.values() for o in r["outputs"])
        caught = len(lost) >= BREAK_NEEDS and not crashed
        ok &= caught
        note = " (the break crashes the seam on every case)" if crashed else ""
        print(f"{head}: {'caught' if caught else 'missed'}, {len(lost)} of {len(stable)} stable cases "
              f"now fail{note}" + (f": {' '.join(lost)}" if lost else ""))
    print(spent_line(), file=sys.stderr)
    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the triage_ticket eval set, or check its breaks.")
    parser.add_argument("--break", dest="which", metavar="ID|all", help="check the breaks instead of the set")
    args = parser.parse_args()
    return run_breaks(args.which) if args.which else run_set()


if __name__ == "__main__":
    sys.exit(main())
