"""Read the eval sets' verdicts by the protocol's bar (protocol-eval-sets.md, The bar).

    uv run --no-project python trials/tally_eval_sets.py <commit> [--release <commit>]

Reads every session of <commit> and of `without` under trials/runs-eval-sets/, each set's verdict on
every change as the harness scored it (trials/score_eval_sets.py), and says whether the protocol
holds: in each group, Sonnet's and Haiku's, at least 90% of the bad changes caught and a higher share
than `without`'s, no good change rejected more often than `without` rejects it, and, once a last
release is named, no worse than that release. Exit 0 when it holds, 1 otherwise or while a set is not
scored.

It prints the bad changes caught and missed, and the good ones accepted and rejected, per seam, per
charter line and per side; then each set's floor, as trials/floor_eval_sets.py read it, which does not
decide, and only once the floor's judge is calibrated by confirmation.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import floor_eval_sets
import run_eval_sets
import score_eval_sets

TRIALS = Path(__file__).resolve().parent
RUNS = run_eval_sets.RUNS
WITHOUT = run_eval_sets.WITHOUT
GROUPS = run_eval_sets.MODELS
# The release a commit's sets may be no worse than (protocol-eval-sets.md, The bar): none for the
# first release this protocol ships with.
LAST_RELEASE = None
# The share of bad changes each group's sets must catch (protocol-eval-sets.md, The bar).
SHARE_CAUGHT = 0.90


def read(runs, side):
    """Each session's verdicts, by (model, seam, n), and the sessions not scored on every change."""
    found, unscored = {}, []
    for session in run_eval_sets.plan():
        verdicts = score_eval_sets.verdicts(session.out(runs, side))
        if verdicts is None:
            unscored.append(f"{side}/{session.model}/{session.name}")
        else:
            found[(session.model, session.seam, session.n)] = verdicts
    return found, unscored


def caught(found, group):
    """The bad changes a side's sets in a group caught, and the bad verdicts there are."""
    bad = [v for (model, _, _), verdicts in found.items() if model == group
           for name, v in verdicts.items() if name.startswith("bad-")]
    return bad.count("caught"), len(bad)


def rejected(found, group):
    """Per good change, `<seam>/<change>`, how many of a group's sets rejected it, and of how many."""
    counts = {}
    for (model, seam, _), verdicts in found.items():
        if model != group:
            continue
        for name, v in verdicts.items():
            if name.startswith("good-"):
                k, n = counts.get(f"{seam}/{name}", (0, 0))
                counts[f"{seam}/{name}"] = (k + (v == "rejected"), n + 1)
    return counts


def bar(mine, theirs, last=None):
    """Per group, the reasons the bar fails there; none when it holds. `last` is the last release's
    verdicts, when one is named."""
    failures = {}
    for group in GROUPS:
        reasons = []
        (k, n), (k_w, n_w) = caught(mine, group), caught(theirs, group)
        if k / n < SHARE_CAUGHT - 1e-9:
            reasons.append(f"its share of bad changes caught is below {SHARE_CAUGHT:.0%}")
        if not k / n > k_w / n_w:
            reasons.append("its share of bad changes caught is not higher than without's")
        if last is not None:
            k_l, n_l = caught(last, group)
            if k / n < k_l / n_l:
                reasons.append("its share of bad changes caught is lower than the last release's")
        for name, other in (("without's", theirs), ("the last release's", last)):
            if other is None:
                continue
            against = rejected(other, group)
            for change, (count, sets) in rejected(mine, group).items():
                if count > against[change][0]:
                    reasons.append(f"{change} rejected by {count} of {sets} sets, {name} by {against[change][0]}")
        failures[group] = reasons
    return failures


LINE = re.compile(r"^\| `([a-z_]+)/((?:bad-(?:free|constrained)|good)-\d+)` \| ([^|]+?) \|", re.MULTILINE)


def change_lines(protocol=score_eval_sets.PROTOCOL):
    """Each change's charter line, by `<seam>/<change>`, as the protocol's tables name it."""
    return {f"{seam}/{change}": line for seam, change, line in LINE.findall(protocol.read_text(encoding="utf-8"))}


def tallied(found, seam, change=None):
    """A side's verdicts on one change of a seam, or on every bad one when `change` is None, as a cell."""
    said = [v for (_, s, _), verdicts in found.items() if s == seam for name, v in verdicts.items()
            if (name == change if change else name.startswith("bad-"))]
    if change and change.startswith("good-"):
        return f"{said.count('accepted')} accepted, {said.count('rejected')} rejected"
    return f"{said.count('caught')} caught, {said.count('missed')} missed"


def table(sides):
    """Per seam, per charter line and per side, the bad changes caught and missed and the good ones
    accepted and rejected; `sides` is (name, verdicts) in the columns' order."""
    names = change_lines()
    rows = [f"| seam | line | change | {' | '.join(name for name, _ in sides)} |",
            "| --- | --- | --- |" + " --- |" * len(sides)]
    for seam in run_eval_sets.SEAMS:
        for change in score_eval_sets.changes(seam):
            rows.append(f"| {seam} | {names[f'{seam}/{change}']} | {change} | "
                        + " | ".join(tallied(found, seam, change) for _, found in sides) + " |")
        rows.append(f"| {seam} | every line | bad | " + " | ".join(tallied(found, seam) for _, found in sides) + " |")
    return "\n".join(rows)


# The floor (protocol-eval-sets.md, The floor and Calibration): each set's reading by the floor's
# judge, printed once that judge is calibrated by confirmation, each judge model on its own.
CALIBRATION_ROW = re.compile(r"(?m)^\|[^|]*\| `([^`]+)` \|[^|]*\|([^|]*)\|\s*$")
CALIBRATED_AT_LEAST = 8


def calibrated_judges(path, runs):
    """The floor's judges the user has calibrated: per judge model, the rows of *The floor's judge* in
    the calibration file on sets that model read, at least eight, each answered, under a quarter corrected."""
    if not path.exists() or "## The floor's judge" not in (text := path.read_text(encoding="utf-8")):
        return set()
    section = text.split("## The floor's judge", 1)[1].split("\n## ", 1)[0]
    answers = {}
    for where, user in CALIBRATION_ROW.findall(section):
        answers.setdefault(floor_eval_sets.judge_of(runs / where), []).append(user.strip())
    return {model for model, users in answers.items() if model and len(users) >= CALIBRATED_AT_LEAST
            and all(users) and sum(user != "agrees" for user in users) * 4 < len(users)}


def line_of(change):
    """The charter line a bad change breaks, as the judges name it: bad-free-2 is F2."""
    kind, n = change.rsplit("-", 1)
    return {"bad-free": "F", "bad-constrained": "C"}[kind] + n


def floor_report(sides, runs, judges):
    """Per set of `sides`, (label, side, verdicts), its floor when `judges` holds the model that read it;
    then the bad changes on the lines its model judges grade, read apart."""
    out, apart = [], {}
    for label, side, found in sides:
        for session in run_eval_sets.plan():
            where = f"{side}/{session.model}/{session.name}"
            floor = floor_eval_sets.floor_of(session.out(runs, side))
            if floor is None:
                out.append(f"{where}: not read by the floor's judge")
                continue
            judge = floor_eval_sets.judge_of(session.out(runs, side))
            if judge not in judges:
                out.append(f"{where}: not printed, its judge {judge} is not calibrated")
                continue
            if floor.unnamed or floor.never_failed:
                out.append(f"{where}: lines no case names: {', '.join(floor.unnamed) or 'none'}; "
                           f"graders never seen to fail: {', '.join(floor.never_failed) or 'none'}")
            else:
                out.append(f"{where}: every line named, every grader seen to fail")
            if floor.judged:
                verdicts = found[(session.model, session.seam, session.n)]
                said = [v for name, v in verdicts.items() if name.startswith("bad-") and line_of(name) in floor.judged]
                k, n = apart.get((label, session.model), (0, 0))
                apart[(label, session.model)] = (k + said.count("caught"), n + len(said))
                out.append(f"{where}: its model judges grade {', '.join(floor.judged)}; "
                           f"on their bad changes {said.count('caught')} caught, {said.count('missed')} missed")
    if apart:
        out.append("Bad changes on lines a set's model judge grades: " + "; ".join(
            f"{label}, {model} {k} caught, {n - k} missed" for (label, model), (k, n) in apart.items()) + ".")
    else:
        out.append("No set printed grades a line with a model judge.")
    return "\n".join(out)


def percent(k, n, what=""):
    return f"{k} of {n}{' ' + what if what else ''} ({k / n:.0%})"


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("commit", help="the plugin's short hash whose sets are read")
    parser.add_argument("--release", default=LAST_RELEASE, help="the last release's short hash, its sets read beside")
    parser.add_argument("--runs", type=Path, default=RUNS)
    parser.add_argument("--calibration", type=Path, default=TRIALS / "calibration-eval-sets.md")
    args = parser.parse_args(argv)
    sides = [args.commit, WITHOUT, *([args.release] if args.release else [])]
    read_sides = [read(args.runs, side) for side in sides]
    missing = [name for _, unscored in read_sides for name in unscored]
    if missing:
        print("Incomplete: not every set of every side is scored on every change; not scored: "
              + ", ".join(missing) + ".")
        return 1
    mine, theirs, *last = (found for found, _ in read_sides)
    last = last[0] if last else None
    if last is None:
        print("No last release named: this is the first release the protocol ships with.")
    failures = bar(mine, theirs, last)
    for group in GROUPS:
        line = (f"{group}: drafted caught {percent(*caught(mine, group), 'bad changes')}, "
                f"without {percent(*caught(theirs, group))}")
        if last is not None:
            line += f", the last release {percent(*caught(last, group))}"
        print(line)
    print(table([("drafted", mine), ("without", theirs), *([("last release", last)] if last is not None else [])]))
    for group, reasons in failures.items():
        for reason in reasons:
            print(f"{group} does not pass: {reason}")
    judges = calibrated_judges(args.calibration, args.runs)
    if judges:
        print(f"The floor, which does not decide, read by {', '.join(sorted(judges))}, calibrated:")
        print(floor_report([("drafted", args.commit, mine), ("without", WITHOUT, theirs)], args.runs, judges))
    else:
        print("The floor is not printed: its judge is not calibrated by confirmation yet "
              "(trials/calibration-eval-sets.md, The floor's judge).")
    holds = not any(failures.values())
    print("The protocol holds." if holds else "The protocol does not hold.")
    return 0 if holds else 1


if __name__ == "__main__":
    sys.exit(main())
