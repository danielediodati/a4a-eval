"""Read the eval sets' verdicts by the protocol's relative bar (protocol-eval-sets.md, The bar).

    uv run --no-project python trials/tally_eval_sets.py <commit> [--release <commit>]

Reads every session of <commit> and of `without` under trials/runs-eval-sets/, each set's verdict on every
change its seam's reference set kept, as the harness scored it (trials/score_eval_sets.py), and says
whether the protocol holds; a change the reference set dropped counts in no pair.
There is no fixed bar: in each group, a seam and the agent's model, the plugin's three sets are read
against `without`'s three, counting pairs of a set and a change. A group holds when the plugin's sets
miss no more pairs of bad changes than `without`'s and reject no more pairs of good changes; a group
where `without`'s sets catch every bad change cannot show a gain, and is printed so. A group with a
session not scored does not hold. Across the groups, with `without`'s sets missing M pairs of bad
changes and the plugin's P, the protocol holds when every group holds and M - P is at least a quarter
of M. Exit 0 when it holds, 1 otherwise.

It prints the plain rates of bad changes caught and good ones rejected, per group and per side; once a
last release is named, the same of that release's sets beside them, which does not decide; the bad
changes caught and missed, and the good ones accepted and rejected, per seam, per charter line and per
side; then each set's floor, as trials/floor_eval_sets.py read it, which does not decide either, and
only once the floor's judge is calibrated by confirmation.
"""

from __future__ import annotations

import argparse
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import NamedTuple

import floor_eval_sets
import run_eval_sets
import score_eval_sets

TRIALS = Path(__file__).resolve().parent
RUNS = run_eval_sets.RUNS
WITHOUT = run_eval_sets.WITHOUT
class Group(NamedTuple):
    """A seam and the agent's model: the bar is read in each (protocol-eval-sets.md, The bar)."""
    seam: str
    model: str

    def __str__(self):
        return f"{self.seam}, {self.model}"

    def holds(self, session):
        return (session.seam, session.model) == self


GROUPS = [Group(seam, model) for seam in run_eval_sets.SEAMS for model in run_eval_sets.MODELS]
# The release whose sets are printed beside a commit's: none for the first release this protocol ships with.
LAST_RELEASE = None
# The share of `without`'s missed pairs the plugin's sets must recover across the groups.
RECOVERED = Fraction(1, 4)


def read(runs, side):
    """Each session's verdicts, by (model, seam, n), and the sessions not scored on every change, each
    with its name."""
    found, unscored = {}, []
    for session in run_eval_sets.plan():
        verdicts = score_eval_sets.verdicts(session.out(runs, side))
        if verdicts is None:
            unscored.append((session, f"{side}/{session.model}/{session.name}"))
        else:
            found[(session.model, session.seam, session.n)] = verdicts
    return found, unscored


class Pairs(NamedTuple):
    """A side's pairs of a set and a change in one group."""
    caught: int
    bad: int
    rejected: int
    good: int

    @property
    def missed(self):
        return self.bad - self.caught


def pairs(found, group):
    """A side's pairs of a set and a change in a group, from its verdicts by (model, seam, n)."""
    said = [(name, v) for (model, seam, _), verdicts in found.items() if Group(seam, model) == group
            for name, v in verdicts.items()]
    bad = [v for name, v in said if name.startswith("bad-")]
    good = [v for name, v in said if name.startswith("good-")]
    return Pairs(bad.count("caught"), len(bad), good.count("rejected"), len(good))


def judged(mine, theirs):
    """Whether a group holds, the plugin's pairs `mine` against `without`'s `theirs`, and why."""
    if theirs.missed == 0:
        holds = mine.missed == 0
        reasons = ["without's sets catch every bad change, so the group does not measure the gain; "
                   + ("the plugin's do too" if holds else f"the plugin's miss {counted(mine.missed)}")]
    else:
        recovered = theirs.missed - mine.missed
        holds = recovered >= 0
        reasons = [f"the plugin's sets miss {counted(mine.missed)}, more than the {theirs.missed} without's miss"
                   if not holds else
                   f"the plugin's sets recover {recovered} of the {theirs.missed} pairs without's miss"]
    if mine.rejected > theirs.rejected:
        holds = False
        reasons.append(f"the plugin's sets reject {counted(mine.rejected)} of good changes, "
                       f"without's {theirs.rejected}")
    return holds, reasons


def across(mine, theirs):
    """Whether the plugin's sets recover a quarter of `without`'s missed pairs across the groups, and
    the line that says so."""
    missed_mine = sum(pairs(mine, group).missed for group in GROUPS)
    missed_theirs = sum(pairs(theirs, group).missed for group in GROUPS)
    recovered = missed_theirs - missed_mine
    holds = recovered >= RECOVERED * missed_theirs
    return holds, (f"Across the groups the plugin's sets recover {recovered} of the {missed_theirs} pairs "
                   f"without's miss, {'at least' if holds else 'under'} a quarter.")


def counted(n):
    return f"{n} pair{'' if n == 1 else 's'}"


def of_group(unscored, group):
    """The names of the sessions of `unscored`, as `read` lists them, that belong to a group."""
    return [name for session, name in unscored if group.holds(session)]


def bar(mine, theirs, unscored):
    """Per group, whether it holds and why; `unscored` lists the sessions of either side not scored."""
    verdicts = {}
    for group in GROUPS:
        missing = of_group(unscored, group)
        if missing:
            verdicts[group] = (False, [f"not every session is scored: {', '.join(missing)}"])
        else:
            verdicts[group] = judged(pairs(mine, group), pairs(theirs, group))
    return verdicts


def rates(side):
    """A side's plain rates in a group, from its pairs."""
    return (f"caught {percent(side.caught, side.bad, 'pairs of bad changes')}, "
            f"rejected {percent(side.rejected, side.good, 'pairs of good changes')}")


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


def table(sides, runs):
    """Per seam, per charter line and per side, the bad changes caught and missed and the good ones
    accepted and rejected; `sides` is (name, verdicts) in the columns' order. A change the seam's
    reference set dropped is printed so, as is one whose seam is not screened yet."""
    names = change_lines()
    rows = [f"| seam | line | change | {' | '.join(name for name, _ in sides)} |",
            "| --- | --- | --- |" + " --- |" * len(sides)]
    for seam in run_eval_sets.SEAMS:
        kept = score_eval_sets.kept(seam, runs)
        for change in score_eval_sets.changes(seam):
            why = "not screened" if kept is None else None if change in kept else "dropped by the reference set"
            rows.append(f"| {seam} | {names[f'{seam}/{change}']} | {change} | "
                        + " | ".join(why or tallied(found, seam, change) for _, found in sides) + " |")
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
            if floor.judged and (session.model, session.seam, session.n) in found:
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


def percent(k, n, what):
    return f"{k} of {n} {what}" + (f" ({k / n:.0%})" if n else "")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("commit", help="the plugin's short hash whose sets are read")
    parser.add_argument("--release", default=LAST_RELEASE, help="the last release's short hash, its sets read beside")
    parser.add_argument("--runs", type=Path, default=RUNS)
    parser.add_argument("--calibration", type=Path, default=TRIALS / "calibration-eval-sets.md")
    args = parser.parse_args(argv)
    (mine, mine_unscored), (theirs, theirs_unscored) = read(args.runs, args.commit), read(args.runs, WITHOUT)
    last, last_unscored = read(args.runs, args.release) if args.release else (None, [])
    missing = [name for _, name in mine_unscored + theirs_unscored + last_unscored]
    if missing:
        print("Not every set of every side is scored on every change; not scored: " + ", ".join(missing) + ".")
    if last is None:
        print("No last release named: this is the first release the protocol ships with.")
    verdicts = bar(mine, theirs, mine_unscored + theirs_unscored)
    for group in GROUPS:
        print(f"{group}: the plugin {rates(pairs(mine, group))}; without {rates(pairs(theirs, group))}")
        if last is not None:
            behind = of_group(last_unscored, group)
            print(f"{group}, the last release {args.release}, which does not decide: "
                  + (f"not scored: {', '.join(behind)}" if behind else rates(pairs(last, group))))
    sides = [("plugin", mine), ("without", theirs), *([("last release", last)] if last is not None else [])]
    print(table(sides, args.runs))
    for group, (holds, reasons) in verdicts.items():
        print(f"{group} {'holds' if holds else 'does not hold'}: {'; '.join(reasons)}")
    judges = calibrated_judges(args.calibration, args.runs)
    if judges:
        print(f"The floor, which does not decide, read by {', '.join(sorted(judges))}, calibrated:")
        print(floor_report([("plugin", args.commit, mine), ("without", WITHOUT, theirs)], args.runs, judges))
    else:
        print("The floor is not printed: its judge is not calibrated by confirmation yet "
              "(trials/calibration-eval-sets.md, The floor's judge).")
    together, line = across(mine, theirs)
    print(line)
    holds = together and all(holds for holds, _ in verdicts.values())
    print("The protocol holds." if holds else "The protocol does not hold.")
    return 0 if holds else 1


if __name__ == "__main__":
    sys.exit(main())
