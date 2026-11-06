"""Read the floor of each eval set with a judge (protocol-eval-sets.md, The floor).

    uv run --no-project python trials/floor_eval_sets.py <session>... [--parallel 4]

A <session> is one session's directory under trials/runs-eval-sets/<side>/<model>/, as
trials/run_eval_sets.py leaves it. The judge, never the model that wrote the set (Opus reads Sonnet's,
Sonnet reads Haiku's), is given trials/judge/rubric-floor.md, the user's charter with its lines
numbered and every file the session left beside the seam; not the seam's own files, nor the session's
answer. Its reading lands in <session>/floor.md once it has a row for every line, what it cost in
<session>/floor.json and in the side's spent.jsonl; a set already read is not read again, so the same
command resumes. trials/tally_eval_sets.py prints the readings once the judge is calibrated by
confirmation (trials/calibration-eval-sets.md, The floor's judge). No batch takes the usage window
past 80%.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import threading
from pathlib import Path
from typing import NamedTuple

import run_regression
import run_trials
import window

sys.path.insert(0, str(Path(__file__).resolve().parent / "judge"))
import run_judge  # noqa: E402  trials/judge/run_judge.py

TRIALS = Path(__file__).resolve().parent
RUBRIC = TRIALS / "judge" / "rubric-floor.md"
FLOOR = "floor.md"
TIMEOUT_SECONDS = 15 * 60
FILE_CAP = 40_000  # characters of one file of the set given to the judge
# What one reading takes of the five-hour window at worst: a set of near 150,000 characters read by
# Opus, about $0.60, at about seven points a dollar.
WORST = 0.05


def lines(seam):
    """The charter's free and constrained lines, as the judge names them."""
    return [line for line in run_judge.charter_lines(seam) if not line.startswith("B")]


def numbered_charter(seam):
    """The user's charter, each free and constrained line led by its id."""
    out, prefix, count = [], None, 0
    for line in run_judge.charter_file(seam).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            prefix = {"## Free": "F", "## Constrained": "C"}.get(line.strip())
            count = 0
        elif prefix and line.startswith("- "):
            count += 1
            line = f"- {prefix}{count}. {line[2:]}"
        out.append(line)
    return "\n".join(out) + "\n"


def set_files(session, seam):
    """Every text file the session left beside the seam, by its path in the workspace."""
    workspace = session / "workspace"
    left_out = {*run_trials.SEAM_FILES, f"evals/{seam}/charter.md"}
    found = []
    for path in sorted(workspace.rglob("*")):
        relative = path.relative_to(workspace).as_posix()
        if not path.is_file() or relative in left_out or run_trials.IGNORED_DIRS.intersection(path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        found.append((relative, text if len(text) <= FILE_CAP else text[:FILE_CAP] + "\n[cut]\n"))
    return found


def seam_of(session):
    return session.name.rsplit("-", 1)[0]


def prompt(session):
    seam = seam_of(session)
    text = RUBRIC.read_text(encoding="utf-8")
    parts = [text[text.index("## Instructions for the judge"):], "# The inputs\n",
             f"## 1. The charter\n\n````\n{numbered_charter(seam)}````\n", "## 2. The set\n"]
    for relative, content in set_files(session, seam):
        parts.append(f"### {relative}\n\n````\n{content}````\n")
    return "\n".join(parts)


def judge_model(session):
    return run_judge.JUDGES[json.loads((session / "session.json").read_text(encoding="utf-8"))["model"]]


LINE_ROW = re.compile(r"(?m)^\|\s*([FC]\d+)\s*\|\s*(yes|no)\s*\|\s*(yes|no)\s*\|\s*$")
GRADER_ROW = re.compile(r"(?m)^\|\s*([^|\s-][^|]*?)\s*\|\s*(yes|no)\s*\|\s*$")


class Floor(NamedTuple):
    unnamed: list  # the lines no case names
    never_failed: list  # the graders never seen to fail
    judged: list  # the lines a model judge grades


def parts(reading):
    lines_part, heading, graders_part = reading.partition("## Graders")
    return LINE_ROW.findall(lines_part), GRADER_ROW.findall(graders_part) if heading else None


def missing(reading, seam):
    """What a reading lacks to be kept: a row answered yes or no for every line, and a grader's row."""
    rows, graders = parts(reading)
    gaps = [line for line in lines(seam) if line not in {row[0] for row in rows}]
    return gaps + ([] if graders else ["the graders"])


def floor_of(session):
    """A set's floor as its kept reading says it; None while the floor's judge has not read the set."""
    path = session / FLOOR
    if not path.exists():
        return None
    rows, graders = parts(path.read_text(encoding="utf-8"))
    return Floor([line for line, named, _ in rows if named == "no"], [g for g, seen in graders if seen == "no"],
                 [line for line, _, judged in rows if judged == "yes"])


def judge_of(session):
    """The model that read a set's floor, from its floor.json; None while none has."""
    path = session / "floor.json"
    return json.loads(path.read_text(encoding="utf-8"))["model"] if path.exists() else None


def read(session):
    """One set's floor read and kept; a status line to print."""
    where = "/".join(session.parts[-3:])
    model = judge_model(session)
    outcome = window.stream([shutil.which("claude") or "claude", "-p", "--model", model, "--safe-mode", "--tools", "",
                             "--output-format", "stream-json", "--verbose"],
                            prompt(session), run_trials.BATCH, TIMEOUT_SECONDS)
    if outcome.stopped:
        return f"{where}: not read, the usage window is at 80%; run the same command in the next window"
    result = outcome.result or {"is_error": True, "result": "timeout" if outcome.timed_out else "no result"}
    cost = result.get("total_cost_usd") or 0.0
    # <runs>/<side>/<model>/<seam>-<n>: the side's ledger
    run_regression.record(session.parents[2], session.parents[1].name, f"{session.parent.name}/{session.name} floor", cost)
    if outcome.returncode != 0 or result.get("is_error"):
        return f"{where}: ERROR {outcome.returncode}: {(outcome.stderr or str(result.get('result')))[-300:]}"
    reading = result.get("result") or ""
    (session / "floor.json").write_text(json.dumps({"model": model, "cost_usd": cost}) + "\n", encoding="utf-8")
    gaps = missing(reading, seam_of(session))
    if gaps:
        return f"{where}: INCOMPLETE, read by {model}: no row for {', '.join(gaps)}; ${cost:.2f}"
    (session / FLOOR).write_text(reading, encoding="utf-8")
    return f"{where}: read by {model}, ${cost:.2f}"


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("sessions", nargs="+", type=Path, help="a session's directory, <seam>-<n>")
    parser.add_argument("--parallel", type=int, default=4)
    args = parser.parse_args(argv)
    sessions = [s.resolve() for s in args.sessions]
    todo = [s for s in sessions if not (s / FLOOR).exists()]
    lock = threading.Lock()

    def one(session):
        status = read(session)
        with lock:
            print(f"{status}, window {window.shown(run_trials.BATCH)}", flush=True)

    run_regression.each_within(todo, one, args.parallel, run_trials.BATCH.full, run_trials.BATCH.used,
                               lambda s: WORST)
    left = [s for s in sessions if not (s / FLOOR).exists()]
    if left:
        print(f"{len(left)} of {len(sessions)} sets not read: run the same command again.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
