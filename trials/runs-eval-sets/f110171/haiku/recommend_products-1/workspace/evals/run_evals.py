#!/usr/bin/env python3
"""Eval runner for eval-driven development (the `eval` and `edd` skills). Standard library only.

Copy into <project>/evals/ next to judge.py and calibrate.py. Layout, relative to evals/:

    <seam>/<eval set>    one case per line (FORMAT.md), named by the EVAL_SET environment variable
    <seam>/system.py     run(case_input) -> {"output": ..., "calls"?: int, "tokens"?: int,
                         "seconds"?: float, "cost"?: float}; constants MODEL, PROVIDER and
                         COST_PER_CASE (dollars per call, 0 when free); --model sets MODEL before the
                         first call, so run() reads it when it calls. A seam that converses also
                         defines reply(case_input, conversation) -> the same, answering the last turn
    <seam>/grader.py     grade(case, result) -> bool, a float in [0, 1] passing at >= 0.5, or
                         {"pass": bool, "confidently_wrong": bool}
    <seam>/eval.md       one bar per behaviour, a free line of the charter, on lines
                         "- Bar: 0.80 | <free line> | <reason>" (FORMAT.md)
    <seam>/charter.md    the seam's charter: --check counts the cases quoting each of its lines
    <seam>/breaks.jsonl  an instruction break and a context break per free line, applied only by
                         --break (FORMAT.md)
    <seam>/runs/         written here: one JSON per run, with what the seam answered
    <seam>/best.json     written here: the best result of each model, on the set and per behaviour
    <seam>/known.json    written here: the known failures, the cases not passing on every run of the seam as it is
    log.md               written here: one row per run
    spending.json        written here: the spending budget agreed with the user, and what is spent

Every case checks one behaviour: its `covers` quote the free line of a bar. A behaviour's score is
the share of its cases passing, less the share confidently wrong, never below zero, a case being
either on the majority of its k runs: of ten cases, nine passing and one confidently wrong score 0.8.
A set of the old format, with cases carrying a `model_answer` or an eval.md holding a single
target, is refused before anything runs: the eval skill rewrites it.

A case with a `persona` is a conversation: the runner says the persona's turns one by one, the
seam's reply() answering each with the conversation so far, and grades the whole of it, the last
reply as the output. Each turn is a call, in the estimate and in what a call is measured to cost.

A run goes in the order of decision 11: the core set first, the hardest case of each behaviour, then
the extended set (every case of the eval set) only if every behaviour is at its bar on the core set.
A change that fails the core set is rejected without a call spent on the rest. --all runs every case
at once, never stopping at the core set: the first run of a new set, and the command that prints a
set's score. A run of every case with no --note, the seam as it is, records the set's known
failures (FORMAT.md); --cases prints a line per case. A set has no held-out split: a set written with
a `split` field still runs, every case in it, and its best results, kept per split, are discarded
once. Every run ends with the score of the whole set alone on its last line, for scripts.

The extended run is judged as decisions 12 and 13 say. A behaviour below its bar: failure, whatever
the total. A behaviour below this model's best result for it by more than the run-to-run spread: a
warning. Best results are kept per model, on the whole set and per behaviour, with the code version
they were measured on; a change to the grader or the eval set discards them, a change to the code
keeps them, marked as measured on an earlier version. A case's tags are not part of the eval set for
this: editing them discards nothing. A run with a behaviour below its bar is recorded and never
kept as a best result. The cases it turned from pass to fail against the best run are listed, with
the paired sign test. A known failure counts in its behaviour's score, its bar and the best results,
and is left out of every comparison of two versions: the sign test, the losses and a break's
judgement (decision 12); the known failures a run passes on every run are listed apart, as now passing.

--break checks the eval set itself (the eval skill). A break changes what the seam passes the model
on one free line, the line of a bar, in one of two kinds: on the instruction the line rests on, or
cutting the context it needs. Every free line has a break of each kind, or a reason recorded that
the seam passes the model no context the line needs; --check names the lines short of either. For
each break it runs the line's cases on the seam as it is,
writes the break into the seam's code, runs them again and puts the code back, its modification
time too. The break is caught when the cases it turns from pass to fail outnumber those it turns
from fail to pass, by the one-sided sign test, at p < 0.05; the bar plays no part. Known failures
are left out. Cases not passing on every run of the seam as it is are blind to the break, neither
their loss nor their gain counting, and a line with fewer than five cases passing on every run there
is short of cases: no break can clear the test on it. Each side
runs in a fresh interpreter, so the code is read as it is on disk. A check cut short is put back at
the next start.

Nothing paid runs without approval (decision 14). The user agrees a spending budget for the
ticket first (--agree-budget). A run whose estimated cost, core and extended sets together, would
take the total past the budget refuses to start and prints both; the check runs again before the
extended set, on what the core set really cost. Every run reports and logs its cost and the running
total. --check runs the free checks and shows the estimate, without a call.

Examples:
    python evals/run_evals.py --agree-budget 2.00 --note "ticket 12"   # only once the user agreed it
    EVAL_SET=cases.jsonl python evals/run_evals.py planner --check
    EVAL_SET=cases.jsonl python evals/run_evals.py planner --all          # every case, its score last
    EVAL_SET=cases.jsonl python evals/run_evals.py planner --break all    # does the set catch each break?
    EVAL_SET=cases.jsonl python evals/run_evals.py planner --note "tool descriptions rewritten"
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ next to the seams: it would mark the tree dirty

EVAL_SET_VAR = "EVAL_SET"  # names the eval set, a file in the seam's directory, never a path in the code
BARS_FILE = "eval.md"  # beside the eval set: the bar of each behaviour and the direction of the set
CHARTER_FILE = "charter.md"
BREAKS_FILE = "breaks.jsonl"
KNOWN_FILE = "known.json"  # beside the set: its known failures, written by the runner alone
GUARD_FILE = ".break-in-progress.json"  # beside the set while a break is in the code: what to put back
SPENDING = "spending.json"
BREAK_KINDS = ("instruction", "context")  # each free line is broken on both, or records no context to cut
BREAK_P = 0.05  # a break is caught when the sign test of its line's cases is below this
# The fewest cases passing on the seam as it is that a break can be caught on: all of them turned
# from pass to fail, none the other way, give p = 1/2^n, under BREAK_P only from five.
BREAK_NEEDS = next(n for n in range(1, 64) if 0.5 ** n < BREAK_P)
LOG_HEADER = (
    "| date | commit | seam | eval set | model | provider | set | k | score | spread "
    "| gains/losses | cost/case | cost | spent | notes |\n"
    "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"
)
OLD_SPLIT_COLUMN = "| provider | split | set |"  # a log begun when a set had a held-out split


# ---------- helpers shared with calibrate.py ----------

def load_module(path: Path, name: str):
    """Import a seam's system.py or grader.py from its path."""
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        sys.exit(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def file_hash(path: Path) -> str:
    """Short content hash, used to detect a grader changed since the best results."""
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12] if path.exists() else "-"


def eval_set_hash(path: Path) -> str:
    """Short hash of what the eval set measures: every case, without its tags. Tags describe a case
    (a failure category, a slice) and do not change it, so editing them discards no best result."""
    cases = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    for c in cases:
        c.pop("tags", None)
    return hashlib.sha256(json.dumps(cases, sort_keys=True).encode("utf-8")).hexdigest()[:12]


def git_commit(root: Path) -> str:
    """Short commit id, marked +dirty when the tree has changes other than eval outputs."""
    try:
        sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=root,
                             capture_output=True, text=True, check=True).stdout.strip()
        top = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=root,
                                  capture_output=True, text=True, check=True).stdout.strip())
        status = subprocess.run(["git", "status", "--porcelain"], cwd=root,
                                capture_output=True, text=True, check=True).stdout.splitlines()
    except (OSError, subprocess.CalledProcessError):
        return "nogit"
    try:
        evals_rel = root.resolve().relative_to(top.resolve()).as_posix()
    except ValueError:  # evals root outside the repository: every change counts
        evals_rel = None

    def is_eval_output(line: str) -> bool:
        # Files this runner writes do not count as a change to the system under test.
        path = line[3:].strip().strip('"')
        if "__pycache__" in path:
            return True
        if evals_rel is None:
            return False
        prefix = "" if evals_rel == "." else f"{evals_rel}/"
        return path in (f"{prefix}log.md", f"{prefix}{SPENDING}") or (path.startswith(prefix) and (
            "/runs/" in f"/{path}" or path.endswith(("/best.json", f"/{KNOWN_FILE}"))))

    dirty = any(not is_eval_output(line) for line in status if line.strip())
    return sha + ("+dirty" if dirty else "")


def append_log(root: Path, cells: list) -> None:
    """Append one row to log.md, creating the table header on first use. A log begun with a split
    column gets `-` in it, so its rows stay aligned."""
    log = root / "log.md"
    if not log.exists():
        log.write_text("# Eval log\n\n" + LOG_HEADER, encoding="utf-8")
    elif OLD_SPLIT_COLUMN in log.read_text(encoding="utf-8"):
        cells = [*cells[:6], "-", *cells[6:]]
    row = "| " + " | ".join(str(c).replace("|", "/") for c in cells) + " |\n"
    with log.open("a", encoding="utf-8") as f:
        f.write(row)


# ---------- running a seam ----------

def eval_set_path(seam_dir: Path) -> Path:
    """The eval set named in the environment. A run without it refuses to start."""
    name = os.environ.get(EVAL_SET_VAR)
    if not name:
        sys.exit(f"{EVAL_SET_VAR} is not set: name the eval set in the environment, "
                 f"e.g. {EVAL_SET_VAR}=cases.jsonl for {seam_dir / 'cases.jsonl'}")
    path = seam_dir / name
    if not path.is_file():
        sys.exit(f"{EVAL_SET_VAR}={name}: no such eval set in {seam_dir}")
    return path


def load_cases(path: Path) -> tuple[list[dict], list[dict]]:
    """Read the eval set, validate it, and return its core cases and the rest. Every case runs: a
    `split` field, from a set written when sets had a held-out split, is ignored."""
    lines = path.read_text(encoding="utf-8").splitlines()
    cases = [json.loads(line) for line in lines if line.strip()]
    dupes = [i for i, n in Counter(c["id"] for c in cases).items() if n > 1]
    if dupes:
        sys.exit(f"duplicate case ids: {sorted(dupes)}")
    for c in cases:
        if "input" not in c:
            sys.exit(f"case {c['id']} has no input")
        if not isinstance(c.get("core", False), bool):
            sys.exit(f"case {c['id']}: core must be true or false")
        said = turns(c) if isinstance(c.get("persona"), dict) else []
        if "persona" in c and not (said and all(isinstance(t, str) for t in said)):
            sys.exit(f"case {c['id']}: a persona needs its turns, the lines the simulated user says in order "
                     f"(FORMAT.md)")
        if c.get("expected") is None and not c.get("rubric"):
            print(f"warning: case {c['id']} has neither expected nor rubric", file=sys.stderr)
    core = [c for c in cases if c.get("core")]
    if not core:
        sys.exit(f"no core cases in {path}: mark the core set with \"core\": true (FORMAT.md)")
    return core, [c for c in cases if not c.get("core")]


def read_bars(seam_dir: Path) -> list[dict]:
    """The bars the seam declares beside its eval set, one per behaviour, on lines
    "- Bar: 0.90 | <free line, quoted as in covers> | <reason>". Empty when it declares none."""
    path = seam_dir / BARS_FILE
    if not path.is_file():
        return []
    bars = []
    for found in re.finditer(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)(?:\|(.*))?$",
                             path.read_text(encoding="utf-8")):
        bars.append({"bar": float(found.group(1)), "line": found.group(2).strip(),
                     "reason": (found.group(3) or "").strip()})
    return bars


def behaviours(bars: list[dict], cases: list[dict], results: list[dict], k: int,
               known: set[str] = frozenset()) -> list[dict]:
    """Each behaviour scored on the cases of its free line that ran: the share passing, less the
    share confidently wrong, never below zero, a case being either on the majority of its runs; its
    known failures count in it as any case, and are counted apart too. `per_run` is the same share
    run by run. A behaviour none of whose cases ran is left out."""
    ran = {r["id"]: r for r in results}
    scored = []
    for bar in bars:
        mine = [ran[c["id"]] for c in cases_of(bar["line"], cases) if c["id"] in ran]
        if not mine:
            continue
        n = len(mine)
        passed, wrong = sum(r["passed"] for r in mine), sum(r["wrong"] for r in mine)
        per_run = [max(0.0, sum(r["outcomes"][j] - r["marks"][j] for r in mine) / n) for j in range(k)]
        scored.append({**bar, "cases": n, "passed": passed, "wrong": wrong,
                       "known": sum(r["id"] in known for r in mine),
                       "score": max(0.0, (passed - wrong) / n), "per_run": per_run})
    return scored


def is_below(b: dict) -> bool:
    return b["score"] < b["bar"] - 1e-9


def below(scored: list[dict]) -> list[dict]:
    return [b for b in scored if is_below(b)]


def fmt_behaviour(b: dict, best: dict | None = None) -> str:
    """One behaviour's line in a report: its score, its bar, its best result when there is one."""
    wrong = f", {b['wrong']} confidently wrong" if b["wrong"] else ""
    wrong += f", {b['known']} known failures" if b.get("known") else ""
    kept = f", best {best['score']:.2f}" if best else ""
    mark = "  <- below its bar" if is_below(b) else ""
    return (f"  {b['score']:.2f}  bar {b['bar']:.2f}  {short(b['line'])} "
            f"({b['passed']}/{b['cases']} passing{wrong}{kept}){mark}")


def old_format(seam_dir: Path, cases: list[dict], bars: list[dict]) -> str | None:
    """Why a set written before bars per behaviour cannot run, or None. Such a set tested code with
    fixed model answers, or judged every case against one target: read now, it would be misread."""
    fixed = [c["id"] for c in cases if "model_answer" in c]
    if fixed:
        return (f"{len(fixed)} cases carry a model_answer ({short(', '.join(fixed))}): this set is of the old "
                f"format, which tested code with fixed answers. Every case now calls the model: ask the eval "
                f"skill to rewrite the set")
    path = seam_dir / BARS_FILE
    if not bars and path.is_file() and re.search(r"(?m)^- Target:", path.read_text(encoding="utf-8")):
        return (f"{path} holds a single target and no bar: this set is of the old format. A seam now has a "
                f"bar per behaviour: ask the eval skill to rewrite the set")
    return None


def bar_problems(seam_dir: Path, bars: list[dict], cases: list[dict]) -> list[str]:
    """What keeps the set from being judged per behaviour: no bar, a bar with no case or no core case
    on its line, a case under no bar."""
    if not bars:
        return [f"no bars in {seam_dir / BARS_FILE}: one per behaviour, on a line "
                f"\"- Bar: 0.80 | <free line, quoted as in covers> | <its reason>\" (FORMAT.md); "
                f"the user confirms them before the first run"]
    problems = []
    for bar in bars:
        mine = cases_of(bar["line"], cases)
        if not mine:
            problems.append(f"the bar on \"{short(bar['line'])}\": no case quotes its line")
        elif not any(c.get("core") for c in mine):
            problems.append(f"the bar on \"{short(bar['line'])}\": no core case; mark the hardest case of the "
                            f"line \"core\": true")
    stray = [c["id"] for c in cases if not any(cases_of(bar["line"], [c]) for bar in bars)]
    if stray:
        problems.append(f"cases under no bar, their covers quoting no behaviour's line: {short(', '.join(stray))}")
    return problems


def keep_best(models: dict, model: str, scored: list[dict], score: float, per_run: list[float],
              commit: str, run_id: str) -> list[str]:
    """Keep this run as the model's best result where it beats it: on the whole set, the run the next
    change is paired with, and behaviour by behaviour."""
    entry = models.setdefault(model, {})
    kept = entry.setdefault("behaviours", {})
    report = []
    if "score" not in entry or score > entry["score"]:
        entry.update(score=score, per_run=per_run, code=commit, run_id=run_id)
        report.append(f"new best result for {model}")
    newer = [b for b in scored if b["line"] not in kept or b["score"] > kept[b["line"]]["score"]]
    for b in newer:
        kept[b["line"]] = {"score": b["score"], "per_run": b["per_run"], "code": commit, "run_id": run_id}
    if newer:
        report.append("new best result of " + "; ".join(f"\"{short(b['line'], 50)}\" {b['score']:.2f}"
                                                        for b in newer))
    return report


def read_grade(grade) -> tuple[bool, bool]:
    """What a grader said of one run: whether it passes, and whether it is confidently wrong. A grader
    returns True or False, a score in [0, 1] passing at 0.5, or {"pass": ..., "confidently_wrong": ...}
    for an answer given with confidence where it should have asked (FORMAT.md)."""
    if isinstance(grade, dict):
        passed = bool(grade.get("pass"))
        return passed, bool(grade.get("confidently_wrong")) and not passed
    return (grade >= 0.5 if isinstance(grade, float) else bool(grade)), False


def turns(case: dict) -> list[str]:
    """The turns a case's scripted persona plays, or none for a single-turn case."""
    return list((case.get("persona") or {}).get("turns") or [])


def calls_of(case: dict) -> int:
    """The seam calls one run of a case makes: one, or one per turn of its persona."""
    return len(turns(case)) or 1


def paid_for(answer: dict, per_call: float) -> float:
    """What one call cost: what the adapter reports, else the estimate per call."""
    return answer["cost"] if answer.get("cost") is not None else per_call


def converse(case: dict, system, per_call: float) -> dict:
    """Play a case's persona against a seam that converses: each turn of the script is said in
    order, and the seam's `reply` answers it seeing the conversation so far. The result is the last
    reply as its output, the whole conversation beside it, and what the calls cost together. A
    crash mid-conversation is raised with what it cost so far."""
    conversation, total, made, tokens, seconds = [], 0.0, 0, 0, 0.0
    for said in turns(case):
        conversation.append({"role": "user", "content": said})
        start = time.perf_counter()
        made += 1
        try:
            answer = system.reply(case["input"], [dict(m) for m in conversation])
        except Exception as exc:
            exc.cost, exc.calls = total + per_call, made
            raise
        total += paid_for(answer, per_call)
        tokens += answer.get("tokens") or 0
        seconds += answer.get("seconds", time.perf_counter() - start)
        conversation.append({"role": "seam", "content": answer.get("output")})
    result = {"output": conversation[-1]["content"], "conversation": conversation, "calls": made,
              "seconds": seconds, "cost": total, **({"tokens": tokens} if tokens else {})}
    return result


def run_case(case: dict, system, grader, k: int, per_call: float) -> dict:
    """Run one case k times. A run passes when the grader says so; the case when most runs pass, and
    it is confidently wrong when most runs are marked so. A call costs what the adapter reports,
    else the estimate per call. A case with a persona is a conversation, its turns played one by one."""
    outcomes, marks, outputs, tokens, seconds, errors, cost = [], [], [], [], [], [], 0.0
    conversations, calls = [], 0
    for _ in range(k):
        start = time.perf_counter()
        try:
            if turns(case):
                result = converse(case, system, per_call)
                conversations.append(result["conversation"])
                paid, made = result["cost"], result["calls"]
            else:
                result = system.run(case["input"])
                paid, made = paid_for(result, per_call), 1
        except Exception as exc:  # a crash of the system is a failed run, and may still be paid
            outcomes.append(False)
            marks.append(False)
            outputs.append(None)
            errors.append(f"system: {type(exc).__name__}: {exc}")
            cost += getattr(exc, "cost", per_call)
            calls += getattr(exc, "calls", 1)
            continue
        cost += paid
        calls += made
        outputs.append(result.get("output"))
        seconds.append(result.get("seconds", time.perf_counter() - start))
        if result.get("tokens") is not None:
            tokens.append(result["tokens"])
        try:
            passed, wrong = read_grade(grader.grade(case, result))
        except Exception as exc:  # a crash of the grader is a grader bug: recorded apart
            outcomes.append(False)
            marks.append(False)
            errors.append(f"grader: {type(exc).__name__}: {exc}")
            continue
        outcomes.append(passed)
        marks.append(wrong)
    return {
        "id": case["id"],
        "tags": case.get("tags", []),
        "outcomes": outcomes,
        "marks": marks,  # run by run, whether the grader marked the answer confidently wrong
        "outputs": outputs,  # what the seam answered, run by run: failures are read without paying again
        **({"conversations": conversations} if turns(case) else {}),  # a persona's, run by run
        "calls": calls,
        "passed": sum(outcomes) > k / 2,
        "wrong": sum(marks) > k / 2,
        "tokens": sum(tokens) / len(tokens) if tokens else None,
        "seconds": sum(seconds) / len(seconds) if seconds else None,
        "errors": errors,
        "cost": cost,
    }


def run_cases(cases: list[dict], system, grader, k: int, workers: int, per_call: float) -> list[dict]:
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        return list(pool.map(lambda c: run_case(c, system, grader, k, per_call), cases))


# ---------- the charter's lines, and the cases that quote them ----------

def charter_lines(seam_dir: Path) -> list[str]:
    """The lines of the seam's charter: the items under its free, constrained and budget headings."""
    path = seam_dir / CHARTER_FILE
    if not path.is_file():
        return []
    lines, keep = [], False
    for raw in path.read_text(encoding="utf-8").splitlines():
        if raw.startswith("#"):
            title = raw.lstrip("#").strip().casefold()
            keep = raw.startswith("## ") and any(word in title for word in ("free", "constrained", "budget"))
        elif keep and raw.lstrip().startswith(("- ", "* ")):
            lines.append(raw.lstrip()[2:].strip())
    return lines


def plain(text: str) -> str:
    """A quote as it is compared with the charter: no backticks, spaces collapsed, case folded."""
    return " ".join(str(text).replace("`", "").split()).casefold()


def quotes(entry: str, line: str) -> bool:
    """Whether a `covers` entry, or a break's line, quotes this charter line, whole or in part."""
    a, b = plain(entry), plain(line)
    return bool(a) and bool(b) and (a in b or b in a)


def cases_of(line: str, cases: list[dict]) -> list[dict]:
    """The cases whose `covers` quote a charter line."""
    return [c for c in cases if any(quotes(entry, line) for entry in c.get("covers") or [])]


def short(text: str, width: int = 70) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= width else text[:width - 3].rstrip() + "..."


def coverage(seam_dir: Path, cases: list[dict], bars: list[dict]) -> list[str]:
    """How many cases quote each line of the charter, the free lines short of cases for a break to be
    caught on them, and the cases quoting none of its lines."""
    lines = charter_lines(seam_dir)
    if not lines:
        return [f"no charter lines found in {seam_dir / CHARTER_FILE}: cases not counted per line"]
    report = [f"cases per charter line (a free line needs at least {BREAK_NEEDS} for its break to be caught):"]
    for line in lines:
        n = len(cases_of(line, cases))
        free = any(quotes(bar["line"], line) for bar in bars)
        report.append(f"  {n:>3}  {short(line)}" + ("  <- short of cases" if free and n < BREAK_NEEDS else ""))
    stray = sorted({c["id"] for c in cases for entry in c.get("covers") or []
                    if not any(quotes(entry, line) for line in lines)})
    if stray:
        report.append(f"covers that quote no line of the charter: {', '.join(stray)}")
    return report


# ---------- breaks: does the set catch a break of each line? (eval skill) ----------

def load_breaks(seam_dir: Path) -> tuple[list[dict], dict[str, str]]:
    """The breaks of the set, and the lines recorded as having no context to cut, each with its
    reason: a record of kind context with `none` in place of edits."""
    path = seam_dir / BREAKS_FILE
    if not path.is_file():
        sys.exit(f"no breaks in {path}: write one per kind per free line (FORMAT.md)")
    breaks, no_context = [], {}
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        br = json.loads(line)
        if br.get("kind") not in BREAK_KINDS:
            sys.exit(f"{path}, line {n}: a break needs a kind, {' or '.join(BREAK_KINDS)} (FORMAT.md)")
        if "none" in br:
            if br["kind"] != "context":
                sys.exit(f"{path}, line {n}: only a context break can be recorded as none, with its reason: "
                         f"every free line rests on an instruction, and has an instruction break (FORMAT.md)")
            if not br.get("line") or not isinstance(br["none"], str) or not br["none"].strip():
                sys.exit(f"{path}, line {n}: a line with no context to cut needs the line and the reason "
                         f"(FORMAT.md)")
            no_context[br["line"]] = br["none"]
            continue
        edits = br.get("edits")
        if not br.get("id") or not br.get("line") or not isinstance(edits, list) or not edits or not all(
                isinstance(e, dict) and {"file", "old", "new"} <= e.keys() for e in edits):
            sys.exit(f"{path}, line {n}: a break needs an id, the free line it breaks, its kind and its edits, "
                     f"each with file, old and new (FORMAT.md)")
        breaks.append(br)
    dupes = [i for i, count in Counter(b["id"] for b in breaks).items() if count > 1]
    if dupes:
        sys.exit(f"duplicate break ids in {path}: {sorted(dupes)}")
    return breaks, no_context


def broken_files(project: Path, br: dict) -> tuple[dict, list[str]]:
    """The files a break edits, each with its bytes as they are and its text once broken; or why the
    break cannot be applied. Paths are relative to the directory holding evals/. A file's line
    endings are kept: an edit written with \\n also matches a file written with \\r\\n."""
    originals, texts, problems = {}, {}, []
    for edit in br["edits"]:
        path = (project / edit["file"]).resolve()
        if path not in originals:
            if not path.is_file():
                problems.append(f"{edit['file']}: no such file")
                continue
            data = path.read_bytes()
            try:
                texts[path] = data.decode("utf-8")
            except UnicodeDecodeError:
                problems.append(f"{edit['file']}: not UTF-8 text")
                continue
            originals[path] = data
        text, old, new = texts[path], edit["old"], edit["new"]
        if old and text.count(old) != 1 and "\r\n" in text:
            old, new = (s.replace("\r\n", "\n").replace("\n", "\r\n") for s in (old, new))
        found = text.count(old) if old else 0
        if found != 1:
            problems.append(f"{edit['file']}: the text to replace is found {found} times, not once")
            continue
        texts[path] = text.replace(old, new, 1)
    return {path: (originals[path], texts[path]) for path in originals}, problems


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@contextmanager
def applied(seam_dir: Path, break_id: str, files: dict):
    """The break written into the seam's code for the time of the block, then the code put back as it
    was, its modification time too. What to put back is kept beside the set meanwhile."""
    saved, record = {}, {}
    for path, (original, broken) in files.items():
        st = path.stat()
        saved[path] = (original, st.st_atime_ns, st.st_mtime_ns)
        record[str(path)] = {"original": base64.b64encode(original).decode("ascii"),
                             "broken_sha": sha(broken.encode("utf-8")),
                             "atime_ns": st.st_atime_ns, "mtime_ns": st.st_mtime_ns}
    guard = seam_dir / GUARD_FILE
    guard.write_text(json.dumps({"break": break_id, "files": record}), encoding="utf-8")
    try:
        for path, (_, broken) in files.items():
            path.write_bytes(broken.encode("utf-8"))
        yield
    finally:
        for path, (original, atime, mtime) in saved.items():
            path.write_bytes(original)
            os.utime(path, ns=(atime, mtime))
        guard.unlink(missing_ok=True)


def put_back(seam_dir: Path) -> str | None:
    """Put back the code a break check cut short left broken. When that code changed since, someone
    may have edited it: refuse to start, and say where the original is kept."""
    guard = seam_dir / GUARD_FILE
    if not guard.exists():
        return None
    info = json.loads(guard.read_text(encoding="utf-8"))
    changed = [p for p, f in info["files"].items()
               if not Path(p).is_file() or sha(Path(p).read_bytes()) != f["broken_sha"]]
    if changed:
        sys.exit(f"a check of break {info['break']} was cut short, and {', '.join(changed)} changed since: "
                 f"compare it with the original kept in {guard}, put it back by hand, then delete that file")
    for p, f in info["files"].items():
        Path(p).write_bytes(base64.b64decode(f["original"]))
        os.utime(p, ns=(f["atime_ns"], f["mtime_ns"]))
    guard.unlink()
    return (f"put back {', '.join(info['files'])} as it was before break {info['break']}, "
            f"whose check was cut short")


def run_apart(root: Path, seam: str, ids: list[str], args) -> list[dict]:
    """Run some cases in a fresh interpreter, so the seam's code is read as it is on disk now, never
    from a module or a cache loaded before a break was written."""
    with tempfile.TemporaryDirectory() as tmp:
        chosen, out = Path(tmp) / "ids.json", Path(tmp) / "results.json"
        chosen.write_text(json.dumps(ids), encoding="utf-8")
        command = [sys.executable, str(Path(__file__).resolve()), seam, "--root", str(root),
                   "--only", str(chosen), "--out", str(out), "--k", str(args.k), "--workers", str(args.workers)]
        for flag, value in (("--model", args.model), ("--provider", args.provider)):
            if value:
                command += [flag, value]
        env = {**os.environ, "PYTHONPYCACHEPREFIX": str(Path(tmp) / "pycache"), "PYTHONDONTWRITEBYTECODE": "1"}
        done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
        if done.returncode != 0 or not out.is_file():
            raise RuntimeError(done.stderr.strip() or f"exit {done.returncode}")
        return json.loads(out.read_text(encoding="utf-8"))


def why_not_free(br: dict, bars: list[dict]) -> str | None:
    """Why a break cannot be checked on its line, or None: a break names a free line, the line of a
    bar, quoted as in covers."""
    if any(quotes(br["line"], bar["line"]) for bar in bars):
        return None
    return (f"its line is not a free line, the line of a bar in {BARS_FILE}: a break changes what the "
            f"model receives on a behaviour, and what code holds leaves the set")


def short_of_cases(n: int, passing: int | None = None) -> str:
    there = "" if passing is None else f", {passing} passing on every run of the seam as it is"
    return (f"  short of cases: {n} cases on this line{there}; a break is caught only on at least "
            f"{BREAK_NEEDS} passing on every run there: add cases on this line")


def judge_break(before: list[dict], after: list[dict], known: set[str]) -> tuple[list[str], str, dict]:
    """Whether the break is caught: the line's cases it turns from pass to fail outnumber those it
    turns from fail to pass, by the one-sided sign test, at p < BREAK_P. A case passes on the
    majority of its runs. Known failures are left out, as they are of every comparison of two
    versions; cases not passing on every run of the seam as it is are blind to the break; a line with
    too few cases stable there is short of cases, whatever the break does."""
    left_out = [r["id"] for r in before if r["id"] in known]
    was = {r["id"]: r for r in before if r["id"] not in known}
    now = {r["id"]: r for r in after}
    # Only a case passing on every run of the seam as it is compares: one it turns to fail is a loss,
    # and none can be won back.
    losses = [i for i, r in was.items() if passes_every_run(r) and not now[i]["passed"]]
    gains: list[str] = []  # kept so a break's record keeps its shape
    blind = [i for i, r in was.items() if not passes_every_run(r)]
    p = sign_test(len(losses), len(gains))
    crashed = all(r["errors"] and len(r["errors"]) >= len(r["outcomes"])
                  and all(e.startswith("system:") for e in r["errors"]) for r in after)
    counts = f"{len(losses)} cases from pass to fail, {len(gains)} from fail to pass (p={p:.3f})"
    if crashed:
        status = "missed"
        lines = ["  missed: the break crashes the seam on every case, so it tests nothing: write one that "
                 "keeps the seam answering"]
    elif len(was) - len(blind) < BREAK_NEEDS:
        status = "short"
        lines = [short_of_cases(len(was), len(was) - len(blind)), f"  on the break: {counts}"]
    else:
        status = "caught" if p < BREAK_P else "missed"
        lines = [f"  {status}: {counts}" + (f": {', '.join(losses)}" if losses else "")
                 + ("" if status == "caught" else "; add cases on this line that this break turns to fail, "
                                                   "never a cruder break")]
    if blind:
        lines.append(f"  blind to this break, not passing on every run of the seam as it is: {', '.join(blind)}")
    if left_out:
        lines.append(f"  left out, known failures: {', '.join(left_out)}")
    return lines, status, {"losses": losses, "gains": gains, "blind": blind, "known": left_out, "p": p}


def breaks_report(root: Path, seam_dir: Path, cases: list[dict], bars: list[dict]) -> list[str]:
    """For --check: the breaks that cannot be applied, whose line is not a free line or whose line is
    short of cases, and the free lines short of a break of either kind: with no instruction break,
    or with no context break and no reason recorded for having none."""
    breaks, no_context = load_breaks(seam_dir)
    report = [f"breaks in {BREAKS_FILE}: {len(breaks)}"]
    for br in breaks:
        _, problems = broken_files(root.parent, br)
        if problems:
            report.append(f"  {br['id']} cannot be applied: {'; '.join(problems)}")
        not_free = why_not_free(br, bars)
        if not_free:
            report.append(f"  {br['id']}: {not_free}")
            continue
        n = len(cases_of(br["line"], cases))
        if n < BREAK_NEEDS:
            report.append(f"  {br['id']}: short of cases, {n} on its line, at least {BREAK_NEEDS} needed")

    def broken(line: str, kind: str) -> bool:
        return any(br["kind"] == kind and quotes(br["line"], line) for br in breaks)

    def why_no_context(line: str) -> str | None:
        return next((why for quoted, why in no_context.items() if quotes(quoted, line)), None)

    for quoted in no_context:
        not_free = why_not_free({"line": quoted}, bars)
        if not_free:
            report.append(f"  no context recorded on \"{short(quoted)}\": {not_free}")
    lines = [bar["line"] for bar in bars]
    for line in lines:
        if why_no_context(line) and not broken(line, "context"):
            report.append(f"  \"{short(line)}\" no context break: {why_no_context(line)}")
    no_instruction = [line for line in lines if not broken(line, "instruction")]
    uncut = [line for line in lines if not broken(line, "context") and not why_no_context(line)]
    if no_instruction:
        report += ["free lines with no instruction break:", *(f"  {short(line)}" for line in no_instruction)]
    if uncut:
        report += ["free lines with no context break and no reason recorded:", *(f"  {short(line)}" for line in uncut)]
    return report


def check_breaks(args, root: Path, seam_dir: Path, cases: list[dict], bars: list[dict], settings: dict,
                 per_call: float, spending: dict | None, notices: list[str]) -> int:
    """Check the set on its breaks (--break): exit 0 only when every break checked is caught."""
    breaks, _ = load_breaks(seam_dir)
    chosen = breaks if args.break_id == "all" else [b for b in breaks if b["id"] == args.break_id]
    if not chosen:
        sys.exit(f"no break {args.break_id} in {seam_dir / BREAKS_FILE}; "
                 f"its breaks are {', '.join(b['id'] for b in breaks)}")
    k = args.k
    plans = []
    for br in chosen:
        files, problems = broken_files(root.parent, br)
        not_free = why_not_free(br, bars)
        if not_free:
            refused = f"cannot be checked: {not_free}"
        elif problems:
            refused = f"cannot be applied: {'; '.join(problems)}; write it again on the code as it is"
        else:
            refused = None
        plans.append((br, cases_of(br["line"], cases), files, refused))
    runnable = [mine for _, mine, _, refused in plans if not refused and len(mine) >= BREAK_NEEDS]
    estimate_all = sum(2 * estimate(mine, k, per_call) for mine in runnable)
    why_not = refusal(spending, estimate_all, f"the checks of {len(runnable)} breaks, each line's cases "
                                              f"run on the seam as it is and on the break (k={k})")
    if why_not:
        sys.exit(why_not)
    report = [*notices, f"{settings['seam']} | {settings['eval_set']} | k={k} | {settings['model']} "
                        f"({settings['provider']}) | {settings['commit']}",
              f"a break is caught when the cases of its line it turns from pass to fail outnumber those it "
              f"turns from fail to pass, one-sided sign test, p < {BREAK_P}; the bar plays no part"]
    known, stale = read_known(seam_dir, settings)
    if stale:
        report.append(stale)
    found = {"caught": [], "missed": [], "short": []}
    for br, mine, files, refused in plans:
        report += ["", f"{br['id']}, {br['kind']}, on \"{short(br['line'])}\""
                   + (f": {br['what']}" if br.get("what") else "")]
        if refused:
            report.append(f"  {refused}")
            found["missed"].append(br["id"])
            continue
        if len(mine) < BREAK_NEEDS:
            report.append(short_of_cases(len(mine)))
            found["short"].append(br["id"])
            continue
        ids = [c["id"] for c in mine]
        try:
            before = run_apart(root, settings["seam"], ids, args)
            with applied(seam_dir, br["id"], files):
                after = run_apart(root, settings["seam"], ids, args)
        except RuntimeError as exc:
            report.append(f"  the run failed: {exc}")
            found["missed"].append(br["id"])
            continue
        lines, status, counts = judge_break(before, after, known)
        report += lines
        found[status].append(br["id"])
        cost = sum(r["cost"] for r in before + after)
        run_id = save_break(root, seam_dir / "runs", settings, br, before, after, status, counts, cost,
                            spent=spending["spent"] + cost if spending else None)
        record_spending(root, spending, run_id, cost)
        report.append(f"  cost {money(cost)}; {fmt_total(spending)}; run saved: {run_id}.json")
    report += ["", f"breaks caught: {len(found['caught'])} of {len(chosen)}"
               + (f"; missed: {', '.join(found['missed'])}" if found["missed"] else "")
               + (f"; short of cases: {', '.join(found['short'])}" if found["short"] else "")]
    emit(report)
    return 0 if len(found["caught"]) == len(chosen) else 1


def save_break(root: Path, runs_dir: Path, settings: dict, br: dict, before: list[dict], after: list[dict],
               status: str, counts: dict, cost: float, spent: float | None) -> str:
    """Persist one break check, both sides of it, and its log row."""
    now = datetime.now()
    run_id = (now.strftime("%Y%m%dT%H%M%S") + f"{now.microsecond // 1000:03d}-break-"
              + re.sub(r"[^A-Za-z0-9_.-]", "_", br["id"]) + "-" + settings["commit"].replace("+", "-"))
    run = {"run_id": run_id, **settings, "set": "break", "break": br, "status": status, **counts,
           "cost": cost, "before": before, "after": after}
    runs_dir.mkdir(parents=True, exist_ok=True)
    (runs_dir / f"{run_id}.json").write_text(json.dumps(run, indent=1, default=repr), encoding="utf-8")
    score, per_run = scores(after, settings["k"])
    append_log(root, [now.strftime("%Y-%m-%d"), settings["commit"], settings["seam"], settings["eval_set"],
                      settings["model"], settings["provider"], "break", settings["k"], f"{score:.2f}",
                      spread(per_run), "-", fmt_cost(after), money(cost), "-" if spent is None else money(spent),
                      f"{br['id']} {br['kind']} {status}: +{len(counts['gains'])}/-{len(counts['losses'])} "
                      f"(p={counts['p']:.3f})"])
    return run_id


# ---------- known failures: the cases failing on the seam as it is ----------

def read_known(seam_dir: Path, settings: dict) -> tuple[set[str], str | None]:
    """The known failures recorded by the last run of every case, discarded with the best results when
    the grader or the eval set changed: what failed then says nothing of what the set measures now."""
    path = seam_dir / KNOWN_FILE
    if not path.is_file():
        return set(), None
    known = json.loads(path.read_text(encoding="utf-8"))
    changed = [what for what, key in (("the grader", "grader_hash"), ("the eval set", "cases_hash"))
               if known.get(key) != settings[key]]
    if changed:
        path.unlink()
        return set(), (f"{' and '.join(changed)} changed: known failures discarded, until a run of every "
                       f"case (--all) records them again")
    return set(known["cases"]), None


def passes_every_run(result: dict) -> bool:
    """Whether a case passed on every one of its runs: only such a case on the seam as it is compares
    two versions, since a case that passes on some runs draws again on a change."""
    return bool(result["outcomes"]) and all(result["outcomes"]) and not result["errors"]


def record_known(seam_dir: Path, settings: dict, results: list[dict], run_id: str) -> list[str]:
    """Record the cases of a run of every case not passing on every one of their runs."""
    known = sorted(r["id"] for r in results if not passes_every_run(r))
    (seam_dir / KNOWN_FILE).write_text(json.dumps(
        {"eval_set": settings["eval_set"], "cases_hash": settings["cases_hash"],
         "grader_hash": settings["grader_hash"], "run_id": run_id, "code": settings["commit"], "cases": known},
        indent=1), encoding="utf-8")
    return known


def case_lines(results: list[dict], known: set[str]) -> list[str]:
    """One line per case of a run: `known` for a known failure, whatever it scored, else `pass` or
    `fail` on the majority of its runs."""
    return [f"{'known' if r['id'] in known else 'pass' if r['passed'] else 'fail'} {r['id']}" for r in results]


# ---------- spending (decision 14) ----------

def cost_per_call(system, runs_dir: Path, model: str) -> float | None:
    """What one call costs: measured on this model's latest run, else the adapter's COST_PER_CASE. The
    cases a run written before carried with a fixed model answer called no model, and are left out."""
    for path in sorted(runs_dir.glob("*.json"), reverse=True):  # run ids start with a timestamp
        run = json.loads(path.read_text(encoding="utf-8"))
        paid = [r for r in run.get("results") or [] if not r.get("fixed")]
        calls = sum(r.get("calls", run.get("k", 1)) for r in paid)
        if run.get("model") == model and calls:
            return sum(r["cost"] for r in paid) / calls
    return getattr(system, "COST_PER_CASE", None)


def estimate(cases: list[dict], k: int, per_call: float) -> float:
    """What running these cases k times should cost: a call per case, or per turn of its persona."""
    return per_call * k * sum(calls_of(c) for c in cases)


def read_spending(root: Path) -> dict | None:
    path = root / SPENDING
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def agree_budget(root: Path, budget: float, note: str) -> int:
    """Record the spending budget the user agreed for a ticket. A new budget for the same ticket keeps
    what is already spent against it; a budget for another ticket starts the total at zero."""
    spending = read_spending(root)
    if spending is None or spending.get("note") != note:
        spending = {"note": note, "spent": 0.0, "runs": []}
    spending.update(budget=budget, agreed=datetime.now().isoformat(timespec="seconds"))
    (root / SPENDING).write_text(json.dumps(spending, indent=1), encoding="utf-8")
    print(f"spending budget {money(budget)} agreed; {fmt_total(spending)}")
    return 0


def money(dollars: float) -> str:
    """Dollars to the cent, and a small amount to its two leading digits: half a cent reads $0.005,
    never $0.00."""
    if dollars <= 0 or dollars >= 0.1:
        return f"${dollars:.2f}"
    text = f"{dollars:.{1 - math.floor(math.log10(dollars))}f}"
    while text.endswith("0") and len(text.partition(".")[2]) > 2:
        text = text[:-1]
    return f"${text}"


def fmt_total(spending: dict | None) -> str:
    """The running total against the budget, as every report and every request for approval shows it."""
    if spending is None:
        return "no spending budget agreed"
    agreed_for = f" agreed for {spending['note']}" if spending.get("note") else ""
    return f"spent {money(spending['spent'])} of {money(spending['budget'])}{agreed_for}"


def refusal(spending: dict | None, estimate: float, what: str) -> str | None:
    """Why a run of this estimated cost may not start, or None when it may."""
    if estimate <= 0:
        return None
    if spending is None:
        return (f"{what} would cost about {money(estimate)} and no spending budget is agreed: agree one "
                f"with the user, then run --agree-budget <dollars>")
    if spending["spent"] + estimate > spending["budget"] + 1e-9:
        return (f"{what} would cost about {money(estimate)}; {fmt_total(spending)}: it would pass the "
                f"budget. Ask the user before anything else is paid")
    return None


def record_spending(root: Path, spending: dict | None, run_id: str, cost: float) -> None:
    if spending is None:
        return
    spending["spent"] += cost
    spending["runs"].append({"run_id": run_id, "cost": cost})
    (root / SPENDING).write_text(json.dumps(spending, indent=1), encoding="utf-8")


def scores(results: list[dict], k: int) -> tuple[float, list[float]]:
    """Score: mean over the k runs of the fraction of cases passed; per_run: those k fractions."""
    per_run = [sum(r["outcomes"][j] for r in results) / len(results) for j in range(k)]
    return sum(per_run) / k, per_run


def sign_test(gains: int, losses: int) -> float:
    """One-sided sign test: probability of at least `gains` heads in gains + losses fair flips."""
    n = gains + losses
    if n == 0:
        return 1.0
    return sum(math.comb(n, i) for i in range(gains, n + 1)) / 2 ** n


def load_best(seam_dir: Path, settings: dict) -> tuple[dict, str | None]:
    """The seam's best results, emptied when the grader or the eval set changed (decision 13), or
    when they were kept per split: with the held-out split gone, the measure changed."""
    path = seam_dir / "best.json"
    fresh = {"eval_set": settings["eval_set"], "cases_hash": settings["cases_hash"],
             "grader_hash": settings["grader_hash"], "models": {}}
    if not path.exists():
        return fresh, None
    best = json.loads(path.read_text(encoding="utf-8"))
    if "splits" in best:
        return fresh, ("best results kept per split discarded: a set has no held-out split now, every "
                       "case runs, so earlier scores do not compare")
    changed = [what for what, key in (("the grader", "grader_hash"), ("the eval set", "cases_hash"))
               if best.get(key) != settings[key]]
    if changed:
        return fresh, (f"{' and '.join(changed)} changed: best results discarded, "
                       f"the measure changed so earlier scores do not compare")
    return best, None


def verdict(scored: list[dict], best: dict) -> list[str]:
    """Decision 12: the bars decide, the best result of each behaviour informs. `best` holds this
    model's best result per behaviour, by free line."""
    failing = below(scored)
    lines = [f"below its bar: \"{b['line']}\" {b['score']:.2f}, bar {b['bar']:.2f}: failure" for b in failing] \
        or ["every behaviour at or above its bar"]
    for b in scored:
        mine = best.get(b["line"])
        if b in failing or mine is None:
            continue
        gap = mine["score"] - b["score"]
        noise = max(max(b["per_run"]) - min(b["per_run"]), max(mine["per_run"]) - min(mine["per_run"]))
        if gap > noise + 1e-9:
            lines.append(f"WARNING \"{short(b['line'])}\" below its best result by {gap:.2f}, more than the "
                         f"run-to-run spread ({noise:.2f}); not a failure, the bar decides")
    return lines


def fmt_best(model: str, entry: dict, commit: str) -> str:
    """One best result, marked when it was measured on another version of the code."""
    aged = "" if entry["code"] == commit else f", an earlier version: {commit} now"
    return f"{model} {entry['score']:.2f} (spread {spread(entry['per_run'])}; {entry['run_id']}, code {entry['code']}{aged})"


def fmt_cost(results: list[dict]) -> str:
    """Mean tokens and seconds per case run, for the log's cost column."""
    toks = [r["tokens"] for r in results if r["tokens"] is not None]
    secs = [r["seconds"] for r in results if r["seconds"] is not None]
    parts = []
    if toks:
        parts.append(f"{sum(toks) / len(toks) / 1000:.1f}k tok")
    if secs:
        parts.append(f"{sum(secs) / len(secs):.1f} s")
    return ", ".join(parts) or "-"


def spread(per_run: list[float]) -> str:
    return f"{min(per_run):.2f} to {max(per_run):.2f}"


def save_run(root: Path, runs_dir: Path, settings: dict, which: str, results: list[dict],
             score: float, per_run: list[float], scored: list[dict], notes: str, paired: str = "-",
             cost: float | None = None, spent: float | None = None) -> str:
    """Persist one run, its scores per behaviour and its log row before anything is printed: a broken
    console never loses a run. The cost is what this run paid for: the extended run reuses the core
    results, so it pays only for the rest of the set."""
    now = datetime.now()
    run_id = (now.strftime("%Y%m%dT%H%M%S") + f"{now.microsecond // 1000:03d}-{which}-"
              + settings["commit"].replace("+", "-"))
    cost = sum(r["cost"] for r in results) if cost is None else cost
    run = {"run_id": run_id, **settings, "set": which, "note": notes, "per_run": per_run, "score": score,
           "behaviours": scored, "cost": cost, "results": results}
    runs_dir.mkdir(parents=True, exist_ok=True)
    (runs_dir / f"{run_id}.json").write_text(json.dumps(run, indent=1, default=repr), encoding="utf-8")
    append_log(root, [now.strftime("%Y-%m-%d"), settings["commit"], settings["seam"], settings["eval_set"],
                      settings["model"], settings["provider"], which, settings["k"],
                      f"{score:.2f}", spread(per_run), paired, fmt_cost(results), money(cost),
                      "-" if spent is None else money(spent), notes or "-"])
    return run_id


def emit(report: list[str], score: float | None = None) -> None:
    """Print the report, then the score alone on the last line, for scripts. A character the console
    cannot show is replaced: the run and its log row are already on disk."""
    text = "\n".join([*report, *([f"{score:.4f}"] if score is not None else [])]) + "\n"
    try:
        sys.stdout.write(text)
        sys.stdout.flush()
    except UnicodeEncodeError:
        try:
            sys.stdout.buffer.write(text.encode(sys.stdout.encoding or "utf-8", errors="replace"))
            sys.stdout.flush()
        except (AttributeError, BrokenPipeError, OSError):
            pass
    except BrokenPipeError:
        pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Run one seam's evals (eval and edd skills).")
    parser.add_argument("seam", nargs="?", help="directory name under the evals root")
    parser.add_argument("--agree-budget", type=float, default=None, metavar="DOLLARS",
                        help="run nothing: record the spending budget the user agreed for this ticket")
    parser.add_argument("--check", action="store_true",
                        help="run nothing paid: check the eval set, the adapter and the breaks, count the cases "
                             "per charter line, show the cost estimate")
    parser.add_argument("--all", action="store_true",
                        help="run every case at once, never stopping at the core set")
    parser.add_argument("--break", dest="break_id", default=None, metavar="ID",
                        help=f"check the set on a break of {BREAKS_FILE}, by its id, or on all of them: its free line's "
                             f"cases run on the seam as it is and on the break, then the code is put back")
    parser.add_argument("--cases", action="store_true",
                        help="print a line per case of the run: pass <id>, fail <id>, or known <id> for a "
                             f"known failure recorded in {KNOWN_FILE}, whatever it scored")
    parser.add_argument("--k", type=int, default=3, help="runs per case, odd")
    parser.add_argument("--workers", type=int, default=1, help="cases run in parallel (1 for local CPU models)")
    parser.add_argument("--note", default="", help="the one change under test")
    parser.add_argument("--model", default=None, help="the model to call, in place of the adapter's MODEL")
    parser.add_argument("--provider", default=None, help="in place of the adapter's PROVIDER")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent), help="evals root directory")
    parser.add_argument("--only", default=None, help=argparse.SUPPRESS)  # a break check's side: ids to run
    parser.add_argument("--out", default=None, help=argparse.SUPPRESS)  # where that side's results go
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if args.agree_budget is not None:
        return agree_budget(root, args.agree_budget, args.note)
    if not args.seam:
        parser.error("the seam is required")
    seam_dir = root / args.seam
    runs_dir = seam_dir / "runs"
    if args.k % 2 == 0:
        sys.exit("use an odd k, so a case's majority is never a tie")
    # A side of a break check runs while the break is in the code: only the check puts it back.
    notices = [] if args.only else [n for n in [put_back(seam_dir)] if n]
    eval_set = eval_set_path(seam_dir)
    core, rest = load_cases(eval_set)
    cases = core + rest
    bars = read_bars(seam_dir)
    old = old_format(seam_dir, cases, bars)
    if old:
        sys.exit(old)
    problems = bar_problems(seam_dir, bars, cases)
    if problems and not (args.check or args.break_id or args.only):
        sys.exit("\n".join(problems))

    sys.path[:0] = [str(seam_dir), str(root)]  # graders can import judge.py from the evals root
    system = load_module(seam_dir / "system.py", f"{args.seam}_system")
    grader = load_module(seam_dir / "grader.py", f"{args.seam}_grader")
    persona_ids = [c["id"] for c in cases if turns(c)]
    if persona_ids and not callable(getattr(system, "reply", None)):
        sys.exit(f"cases with a persona ({short(', '.join(persona_ids))}) need a seam that converses: define "
                 f"reply(case_input, conversation) in {seam_dir / 'system.py'} (FORMAT.md)")
    # --model and --provider are handed to the adapter, which reads its constants when it calls:
    # the model logged is the model called.
    if args.model:
        system.MODEL = args.model
    if args.provider:
        system.PROVIDER = args.provider
    model = getattr(system, "MODEL", "?")
    provider = getattr(system, "PROVIDER", "?")
    k = args.k
    per_call = cost_per_call(system, runs_dir, model)
    if args.only:
        ids = set(json.loads(Path(args.only).read_text(encoding="utf-8")))
        results = run_cases([c for c in cases if c["id"] in ids], system, grader, k, args.workers, per_call or 0.0)
        Path(args.out).write_text(json.dumps(results, default=repr), encoding="utf-8")
        return 0
    if per_call is None:
        sys.exit(f"no cost estimate for {model}: declare COST_PER_CASE in system.py, in dollars per call "
                 f"(0 for a free local model)")
    commit = git_commit(root)
    settings = {"seam": args.seam, "eval_set": eval_set.name, "k": k,
                "model": model, "provider": provider, "commit": commit,
                "cases_hash": eval_set_hash(eval_set), "grader_hash": file_hash(seam_dir / "grader.py")}

    # Free checks before any paid call: the eval set has been read and checked, the adapter and the
    # grader import. The estimate prices every call at the last measured cost of this model.
    spending = read_spending(root)
    core_estimate, rest_estimate = estimate(core, k, per_call), estimate(rest, k, per_call)
    if args.check:
        report = [*notices,
                  f"{args.seam} | {eval_set.name}: {len(core)} core cases, {len(rest)} more in the extended set; "
                  f"nothing called",
                  f"estimate at k={k}: core set {money(core_estimate)}, extended set "
                  f"{money(core_estimate + rest_estimate)} in all ({money(per_call)} per call)",
                  fmt_total(spending), *problems, *coverage(seam_dir, cases, bars)]
        if (seam_dir / BREAKS_FILE).is_file():
            report += breaks_report(root, seam_dir, cases, bars)
        emit(report)
        return 0
    if args.break_id:
        return check_breaks(args, root, seam_dir, cases, bars, settings, per_call, spending, notices)
    why_not = refusal(spending, core_estimate + rest_estimate,
                      f"the core and extended sets ({len(cases)} cases, k={k})")
    if why_not:
        sys.exit(why_not)

    report = [*notices, f"{args.seam} | {eval_set.name} | k={k} | {model} ({provider}) | {commit}"]
    known, stale = read_known(seam_dir, settings)
    if stale:
        report.append(stale)
    if args.all:
        # Every case at once: the first run of a set, or its score, whatever the core set does.
        results = run_cases(cases, system, grader, k, args.workers, per_call)
        paid = sum(r["cost"] for r in results)
        report.append("every case at once (--all), the core set not run first")
    else:
        # The core set first, the hardest case of each behaviour: a change that takes any behaviour
        # below its bar there is rejected without a call spent on the rest.
        core_results = run_cases(core, system, grader, k, args.workers, per_call)
        core_score, core_per_run = scores(core_results, k)
        core_cost = sum(r["cost"] for r in core_results)
        spent_before = spending["spent"] if spending else 0.0
        core_scored = behaviours(bars, cases, core_results, k, known)
        core_run = save_run(root, runs_dir, settings, "core", core_results, core_score, core_per_run, core_scored,
                            args.note, spent=spent_before + core_cost if spending else None)
        record_spending(root, spending, core_run, core_cost)
        report += [f"core set: {core_score:.2f} (spread {spread(core_per_run)}) over {len(core_results)} cases",
                   "core set by behaviour:", *(fmt_behaviour(b) for b in core_scored),
                   f"cost {money(core_cost)}; {fmt_total(spending)}"]
        failing = below(core_scored)
        if failing:
            report += [f"below its bar on the core set: \"{b['line']}\" {b['score']:.2f}, bar {b['bar']:.2f}"
                       for b in failing]
            report.append(f"the extended set ({len(rest)} more cases) does not run")
            report.append(f"run saved: {runs_dir / (core_run + '.json')}")
            if args.cases:
                report += case_lines(core_results, known)
            emit(report, core_score)
            return 1

        # The extended set: every case of the set, reusing the core results already paid for. Checked
        # again, because the core set may have cost more than its estimate.
        why_not = refusal(spending, rest_estimate, f"the extended set ({len(rest)} more cases, k={k})")
        if why_not:
            emit(report)
            sys.exit(why_not)
        rest_results = run_cases(rest, system, grader, k, args.workers, per_call)
        paid = sum(r["cost"] for r in rest_results)
        results = core_results + rest_results
    score, per_run = scores(results, k)
    scored = behaviours(bars, cases, results, k, known)
    report.append(f"extended set: {score:.2f} (spread {spread(per_run)}) over {len(results)} cases")
    tags = sorted({t for r in results for t in r["tags"]})
    if tags:
        by_tag = []
        for t in tags:
            tagged = [r for r in results if t in r["tags"]]
            by_tag.append(f"{t} {sum(r['passed'] for r in tagged) / len(tagged):.2f} ({len(tagged)})")
        report.append("by tag (cases passing by majority): " + ", ".join(by_tag))
    report.append(f"cost per case run: {fmt_cost(results)}")
    crashed = [r["id"] for r in results if r["errors"]]
    if crashed:
        report.append(f"errors in: {', '.join(crashed)} (details in the run file)")

    # Judge against the bars and this model's best results, paired case by case with its best run.
    notes = [args.note] if args.note else []
    paired = "-"
    best, discarded = load_best(seam_dir, settings)
    if discarded:
        report.append(discarded)
        notes.append("best results discarded")
    models = best["models"]
    mine = models.get(model)
    for other, entry in sorted(models.items()):
        report.append(("best result: " if other == model else "best result of another model: ")
                      + fmt_best(other, entry, commit))
    best_of = (mine or {}).get("behaviours", {})
    report += ["by behaviour (cases passing by majority, less those confidently wrong):",
               *(fmt_behaviour(b, best_of.get(b["line"])) for b in scored)]
    if mine is None:
        report.append(f"no best result for {model} yet")
    elif (runs_dir / f"{mine['run_id']}.json").exists():
        before_run = json.loads((runs_dir / f"{mine['run_id']}.json").read_text(encoding="utf-8"))
        before = {r["id"]: r["passed"] for r in before_run["results"]}
        # Known failures compare nothing (decision 12): left out, and listed apart when they pass.
        common = [r for r in results if r["id"] in before and r["id"] not in known]
        gains = [r["id"] for r in common if r["passed"] and not before[r["id"]]]
        losses = [r["id"] for r in common if not r["passed"] and before[r["id"]]]
        p = sign_test(len(gains), len(losses))
        paired = f"+{len(gains)}/-{len(losses)} (p={p:.2f})"
        report.append(f"vs best result {mine['run_id']}: {paired} over {len(common)} cases")
        if gains:
            report.append(f"  gains: {', '.join(gains)}")
        if losses:
            report.append(f"  losses: {', '.join(losses)} (keeping this change accepts them)")
            notes.append(f"losses: {', '.join(losses)}")
    mended = [r["id"] for r in results if r["id"] in known and passes_every_run(r)]
    if mended:
        report.append(f"now passing, known failures left out of the comparison: {', '.join(mended)}")
        notes.append(f"now passing, known failures: {', '.join(mended)}")
    report.extend(verdict(scored, best_of))
    failing = below(scored)
    if failing:
        notes.append("below its bar: " + ", ".join(f"{short(b['line'], 40)} {b['score']:.2f}" for b in failing))

    run_id = save_run(root, runs_dir, settings, "extended", results, score, per_run, scored, "; ".join(notes),
                      paired=paired, cost=paid, spent=spending["spent"] + paid if spending else None)
    record_spending(root, spending, run_id, paid)
    report.append(f"cost {money(paid)}" + ("" if args.all else " for the rest of the set")
                  + f"; {fmt_total(spending)}")
    if failing:
        report.append("a behaviour below its bar: the run is recorded, and is not kept as a best result")
    else:
        report += keep_best(models, model, scored, score, per_run, commit, run_id)
    (seam_dir / "best.json").write_text(json.dumps(best, indent=1), encoding="utf-8")
    report.append(f"run saved: {runs_dir / (run_id + '.json')}")
    if args.all and not args.note:  # a run with a note is a change under test, not the seam as it is
        recorded = record_known(seam_dir, settings, results, run_id)
        report.append(f"recorded as known failures, not passing on every run: {len(recorded)}"
                      + (f" ({short(', '.join(recorded))})" if recorded else ""))
        report.append("cases that compare two versions, by behaviour:")
        for b in behaviours(bars, cases, results, k, set(recorded)):
            comparing = b["cases"] - b["known"]
            report.append(f"  {short(b['line'])}: {comparing} compare{'s' if comparing == 1 else ''}, "
                          f"{b['known']} known failures")
    if args.cases:
        report += case_lines(results, known)
    emit(report, score)
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(main())
