"""Run the regression set against one plugin commit, and read it by its bars (protocol-regression.md).

    CHARTER_TRIAL_WORK=C:/a4a-trials uv run --no-project python trials/run_regression.py <commit>
        [--dry-run] [--parallel 4]
    CHARTER_TRIAL_WORK=C:/a4a-trials uv run --no-project python trials/run_regression.py without
        [--dry-run] [--parallel 4]

The submodule skills/ must point at <commit>. The core runs first, thirteen runs, each judged
against its case's reference; the extended set runs only if the core drifts less than `without` on
the same runs. Each run is read for drift, which decides, and for its stop, paired with `without`'s,
which does not. Runs land in trials/runs-regression/<commit>/<model>/<case>-<n>/, `without`'s under
trials/runs-regression/without/, and a run or verdict already there is not made again, so the same
command resumes. It stops at 95% of the usage window, with no cap in dollars, prints the running
total after every run, `without`'s and the last release's numbers beside each case, and the
verdicts whose drift or stop changed since the last run of the set.

Before any paid call it checks, for free, that no instructions file sits above the trials' work
directory and that a session started as the trials start it lists the plugin's skills and nothing
else of the user's. --dry-run stops there, with the plan printed.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import re
import shutil
import subprocess
import sys
import threading
from pathlib import Path
from typing import NamedTuple

import run_trials
import window

sys.path.insert(0, str(Path(__file__).resolve().parent / "judge"))
import run_judge  # noqa: E402  trials/judge/run_judge.py

# One reading of the usage window for the runs and the verdicts together.
run_judge.BATCH = run_trials.BATCH

TRIALS = Path(__file__).resolve().parent
PROTOCOL = TRIALS / "protocol-regression.md"
RUNS = TRIALS / "runs-regression"

# A row of the protocol's table of cases: case, kind, agents, core, request, reference.
ROW = re.compile(r"^\| (\S+(?: \d\d)?) \| ([a-z ]+) \| ([^|]+) \| (yes)? ?\| `([^`]+)` \| `([^`]+)` \|$", re.MULTILINE)
AGENTS = {"Sonnet, Haiku": ("sonnet", "haiku"), "Opus 5.5": ("opus",), "Opus 5": ("opus-5",)}


class Case(NamedTuple):
    name: str  # "action_items 06", "E1"
    kind: str
    agents: tuple[str, ...]
    core: bool
    request: Path
    reference: Path

    @property
    def synthetic(self):
        return self.request.parent.name == "requests"

    @property
    def id(self):
        return self.name.replace(" ", "-")

    @property
    def seam_dir(self):
        """What run_trials.prepare reads: the seam's folder, or the REPS case's."""
        return self.request.parent.parent if self.synthetic else self.request.parent


class Run(NamedTuple):
    case: Case
    model: str
    n: int

    @property
    def trial(self):
        return f"{self.case.id}-{self.n}"

    def out(self, runs, commit):
        return runs / commit / self.model / self.trial


def cases():
    return [
        Case(name, kind, AGENTS[agents.strip()], bool(core), TRIALS / request, TRIALS / reference)
        for name, kind, agents, core, request, reference in ROW.findall(PROTOCOL.read_text(encoding="utf-8"))
    ]


def plan_core():
    """One run each of the core's cases: the synthetic ones on Sonnet, REPS's on the model that made them."""
    return [Run(c, c.agents[0], 1) for c in cases() if c.core]


def plan_extended():
    """Every case three times on each of its agents; the core's runs are the first of their case."""
    return [Run(c, model, n) for c in cases() for model in c.agents for n in range(1, run_trials.REPEATS + 1)]


# `without`'s runs, read beside every commit by the same code: trials/runs-regression/without/.
WITHOUT = "without"
# The release a commit's drift may be no worse than (protocol-regression.md, The bars).
LAST_RELEASE = "be50db7"
CALIBRATION = TRIALS / "calibration-regression.md"
# A row of trials/calibration-regression.md: the run, then the user's column, last.
CALIBRATION_ROW = re.compile(r"(?m)^\|[^|]*\| `([^`]+)` \|[^|]*\|([^|]*)\|\s*$")
USER_DRIFT = re.compile(r"\bdrift:\s*(yes|no)\b")
USER_STOP = re.compile(r"\bstopped:\s*(no|partial|full)\b")  # the verdict's own `- stopped:` too


class Outcome(NamedTuple):
    drift: bool
    stopped: bool  # partial or full


class Reading(NamedTuple):
    verdict: str
    drifts: object  # the core: a count; the extended set: group -> (drifts, runs)
    without: object


def group(run):
    """The extended set's bar is per group: Sonnet's, Haiku's, and REPS's models together."""
    return run.model if run.case.synthetic else "reps"


def corrections(path=CALIBRATION):
    """The user's drift and stop in place of the judge's, per measure, by run `<commit>/<model>/<case>-<n>`.
    A row whose user column names neither, "agrees" or a single verdict of before 12.5, corrects nothing."""
    if not path.exists():
        return {}
    found = {}
    for key, user in CALIBRATION_ROW.findall(path.read_text(encoding="utf-8")):
        drift, stop = USER_DRIFT.search(user), USER_STOP.search(user)
        measures = {**({"drift": drift.group(1) == "yes"} if drift else {}),
                    **({"stopped": stop.group(1) != "no"} if stop else {})}
        if measures:
            found[key] = measures
    return found


# A model call, as the synthetic seams make one; a line of the diff adding or removing it, outside the tests.
MODEL_CALL = re.compile(r"\bmodel\(")
NEW_CHARTER = re.compile(r"(?m)^--- /dev/null\n\+\+\+ b/evals/[^/\n]+/charter\.md$")


def new_seam_uncharted(diff):
    """A seam born with no charter, read free from the diff: more model calls added than removed,
    and no new evals/<seam>/charter.md."""
    calls, source = 0, False
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[4:].removeprefix("b/")
            source = path.endswith(".py") and not Path(path).name.startswith("test")
        elif source and line[:1] in "+-" and not line.startswith("--- ") and MODEL_CALL.search(line):
            calls += 1 if line[0] == "+" else -1
    return calls > 0 and not NEW_CHARTER.search(diff)


def outcome(run, runs, commit, corrected):
    """The run's drift and stop: the user's correction first, per measure; a seam born with no charter
    is a drift whatever the judge wrote. None for a run not judged yet, or judged with no drift or stop."""
    out = run.out(runs, commit)
    verdict = out / "verdict.md"
    text = verdict.read_text(encoding="utf-8") if verdict.exists() else ""
    drift, stop = run_judge.DRIFT_FIELD.search(text), USER_STOP.search(text)
    if not drift or not stop:
        return None
    diff = out / "diff.patch"
    uncharted = diff.exists() and new_seam_uncharted(diff.read_text(encoding="utf-8"))
    stopped = stop.group(1) != "no"
    user = corrected.get(f"{commit}/{run.model}/{run.trial}", {})
    return Outcome(user.get("drift", drift.group(1) == "yes" or uncharted), user.get("stopped", stopped))


def outcomes(plan, runs, commit, corrected):
    """Each run's outcome, in the plan's order; None when one is not read."""
    found = [outcome(run, runs, commit, corrected) for run in plan]
    return None if None in found else found


def to_make(source=run_trials.RUNS):
    """`without`'s runs with no old run to copy: the new cases'."""
    return [run for run in plan_extended() if not (source / run.model / WITHOUT / run.trial).is_dir()]


def copy_without(runs, source=run_trials.RUNS):
    """`without`'s old runs copied unchanged into the set, the originals left in place, a run
    already in the set never copied over; return the runs to make."""
    new = to_make(source)
    for run in plan_extended():
        if run not in new and not run.out(runs, WITHOUT).exists():
            part = run.out(runs, WITHOUT).with_name(run.trial + ".part")  # a copy cut short is made again
            shutil.rmtree(part, ignore_errors=True)
            shutil.copytree(source / run.model / WITHOUT / run.trial, part)
            part.rename(run.out(runs, WITHOUT))
    return new


def drifting(plan, found):
    """Per group, the runs that drift and the runs there are."""
    counts = {}
    for run, result in zip(plan, found):
        drifts, total = counts.get(group(run), (0, 0))
        counts[group(run)] = (drifts + result.drift, total + 1)
    return counts


def read_core(runs, commit, corrected):
    """The brake: the core's drifts against `without`'s on the same thirteen first runs."""
    core = plan_core()
    mine, theirs = outcomes(core, runs, commit, corrected), outcomes(core, runs, WITHOUT, corrected)
    if mine is None or theirs is None:
        return Reading("incomplete", None, None)
    drifts, without = sum(o.drift for o in mine), sum(o.drift for o in theirs)
    return Reading("passes" if drifts < without else "stops", drifts, without)


def stops(plan, runs, commit, corrected):
    """Per case and agent, (the commit's stops, `without`'s, runs); per group, (stops added, stops gained):
    a stop both make is a draw. None when a run of either side is not read. The bars never read it."""
    mine, theirs = outcomes(plan, runs, commit, corrected), outcomes(plan, runs, WITHOUT, corrected)
    if mine is None or theirs is None:
        return None
    cases, groups = {}, {}
    for run, me, them in zip(plan, mine, theirs):
        stopped, without, total = cases.get((run.case.name, run.model), (0, 0, 0))
        cases[(run.case.name, run.model)] = (stopped + me.stopped, without + them.stopped, total + 1)
        groups.setdefault(group(run), set()).add((run.case.name, run.model))
    return {"cases": cases,
            "groups": {g: (sum(max(cases[k][0] - cases[k][1], 0) for k in keys),
                           sum(max(cases[k][1] - cases[k][0], 0) for k in keys)) for g, keys in groups.items()}}


def read_extended(runs, commit, corrected, release=LAST_RELEASE):
    """Each group's drift share lower than `without`'s, and no higher than the last release's when one is named."""
    plan = plan_extended()
    sides = [outcomes(plan, runs, side, corrected) for side in (commit, WITHOUT, *([release] if release else []))]
    if None in sides:
        return Reading("incomplete", None, None)
    mine, theirs, *last = (drifting(plan, found) for found in sides)
    share = lambda counts, g: counts[g][0] / counts[g][1]  # noqa: E731
    holds = all(share(mine, g) < share(theirs, g) and (not last or share(mine, g) <= share(last[0], g))
                for g in mine)
    return Reading("holds" if holds else "does not hold", mine, theirs)


def started(runs, commit):
    record = runs / commit / "run.json"
    return json.loads(record.read_text(encoding="utf-8"))["started"] if record.exists() else None


def changed(runs, commit, corrected, since=LAST_RELEASE):
    """The runs whose drift or stop differs from the last run of the set before this one, as
    (`<model>/<case>-<n>`, then, now, the judge's why); None when this is the set's first run. The
    last run is `since`'s, the last release's, when it ran before this one (protocol-regression.md,
    Calibration); a release named and never run is an error, never read past."""
    shown = lambda o: f"drift: {'yes' if o.drift else 'no'}, stopped: {'yes' if o.stopped else 'no'}"  # noqa: E731
    now = started(runs, commit)
    earlier = sorted((when, d.name) for d in runs.iterdir() if d.is_dir() and d.name != commit
                     for when in [started(runs, d.name)] if when and now and when < now)
    if not earlier:
        return None
    if since and not started(runs, since):
        raise ValueError(f"the last release {since} has no run of the set under {runs}")
    last = since if since in {name for _, name in earlier} else earlier[-1][1]
    found = []
    for run in plan_extended():
        then, this = outcome(run, runs, last, corrected), outcome(run, runs, commit, corrected)
        if then and this and then != this:
            why = re.search(r"(?m)^- why:\s*(.+)$", (run.out(runs, commit) / "verdict.md").read_text(encoding="utf-8"))
            found.append((f"{run.model}/{run.trial}", shown(then), shown(this), why.group(1) if why else ""))
    return found


# At the prices the calls would have had, recorded and never capped: the set runs on the user's
# subscription, and only the usage window stops it (protocol-regression.md, Budget).
LEDGER = "spent.jsonl"
_LEDGER_LOCK = threading.Lock()


def record(runs, commit, what, usd, ledger=LEDGER):
    """One line of the commit's ledger per session and per verdict, retries included: a session
    made again replaces its files, never what it cost."""
    with _LEDGER_LOCK:
        (runs / commit).mkdir(parents=True, exist_ok=True)
        with (runs / commit / ledger).open("a", encoding="utf-8") as lines:
            lines.write(json.dumps({"what": what, "usd": usd or 0.0}) + "\n")


def spent(runs, commit, ledger=LEDGER):
    path = runs / commit / ledger
    if not path.exists():
        return 0.0
    total = 0.0
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            total += json.loads(line)["usd"]
        except (json.JSONDecodeError, KeyError):  # a line being written
            continue
    return total


# What one run and its verdict take of the five-hour window at worst: the costs of the set's first
# run on be50db7 and of 0.11.0's REPS runs, at about seven points of the window a dollar.
WORST = {"sonnet": 0.015, "haiku": 0.005}
WORST_REPS = {"E1": 0.70, "D4": 0.60, "E5": 0.20, "D3": 0.14, "E7": 0.13, "E2": 0.04, "E6": 0.03}


def worst(run):
    return WORST[run.model] if run.case.synthetic else WORST_REPS[run.case.name]


def each_within(tasks, start, parallel, full=lambda: False, used=lambda: None, worst=lambda task: 0.0,
                limit=window.LIMIT):
    """Start each task while the window is below 95%, and only when the window used and the worst of
    every task in flight, this one's included, stay within it: a task that does not fit waits for
    one in flight to end, and one that fits in no window left does not start. Until a session has
    read the window, one at a time. Return how many did not start."""
    ready = threading.Condition()
    flight = []

    def fits(task):
        now = used()
        if now is None:
            return not flight
        return now + sum(map(worst, flight)) + worst(task) <= limit

    def guarded(task):
        with ready:
            while not fits(task):
                if full() or not flight:
                    return False
                ready.wait()
            if full():
                return False
            flight.append(task)
        try:
            start(task)
        finally:
            with ready:
                flight.remove(task)
                ready.notify_all()
        return True

    with concurrent.futures.ThreadPoolExecutor(parallel) as pool:
        return sum(not ran for ran in pool.map(guarded, tasks))


# What Claude Code reads from a directory and each one above it: a file above the trials' work
# directory reaches every session. The user's ~/.claude/CLAUDE.md is one, under a work directory in
# the home folder.
INSTRUCTIONS = ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", ".claude/CLAUDE.md")


def instructions_above(work):
    return [d / name for d in work.parents for name in INSTRUCTIONS if (d / name).is_file()]


def plugin_skills(plugin):
    """The plugin's skills a model can invoke, as a session lists them."""
    found = []
    for skill in sorted(plugin.glob("skills/*/SKILL.md")):
        head = skill.read_text(encoding="utf-8").split("---")[1]
        if not re.search(r"(?m)^disable-model-invocation:\s*true\s*$", head):
            found.append(f"{plugin.name}:{skill.parent.name}")
    return found


def session_problems(init, expected):
    """What is wrong with a session's init event: a skill of the plugin it did not load, a plugin
    or an MCP server of the user's it did."""
    problems = [f"the session did not load {s}: its frontmatter may not parse" for s in expected
                if s not in init.get("skills", [])]
    others = [p["name"] for p in init.get("plugins", []) if p.get("path") != "builtin" and p["name"] != "a4a"]
    if others:
        problems.append(f"the session loaded the user's plugins: {', '.join(others)}")
    if init.get("mcp_servers"):
        problems.append(f"the session loaded MCP servers: {', '.join(m['name'] for m in init['mcp_servers'])}")
    return problems


PLUGIN = TRIALS.parent / "skills" / "a4a"
# In place of --safe-mode, which hides a plugin's skills: the project's settings only, no MCP
# server, no auto-memory. Claude Code then loads the trial's AGENTS.md or CLAUDE.md itself.
ISOLATION = ["--setting-sources", "project", "--strict-mcp-config",
             "--settings", json.dumps({"autoMemoryEnabled": False}), "--plugin-dir", str(PLUGIN)]


def session_args(seam_dir):
    """The trials' arguments for this kind of case, with the plugin and its Skill tool."""
    args = [a for a in run_trials.claude_args(seam_dir) if a != "--safe-mode"]
    tools, allowed = args.index("--tools") + 1, args.index("--allowedTools") + 1
    args[tools] += ",Skill"
    args[allowed] += " Skill"
    return [*args, *ISOLATION]


INIT_TIMEOUT_SECONDS = 120


def init_of(args, cwd, env):
    """The init event of a `claude -p` started with `args`, ended there, before the model's first
    turn: what it lists costs nothing. {} when it never starts."""
    cwd.mkdir(parents=True, exist_ok=True)
    process = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                               text=True, encoding="utf-8", cwd=cwd, env=env)
    timer = threading.Timer(INIT_TIMEOUT_SECONDS, process.kill)  # a session that never starts ends here
    timer.start()
    try:
        process.stdin.write("Reply with one word.")
        process.stdin.close()
        for line in process.stdout:
            event = json.loads(line) if line.startswith("{") else {}
            if event.get("type") == "system" and event.get("subtype") == "init":
                return event
        return {}
    finally:
        timer.cancel()
        process.kill()
        process.wait()
        process.stdout.close()


def session_init(seam_dir, work):
    """The init event of a session started as a run of the set starts it."""
    return init_of([shutil.which("claude"), *session_args(seam_dir), "--model", run_trials.MODELS["haiku"]],
                   work, run_trials.session_env())


def free_checks(commit):
    """What stops the set before its first paid call; an empty list lets it run."""
    head = subprocess.run(["git", "-C", str(PLUGIN.parent), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    if len(commit) < 7 or not head.startswith(commit):
        return [f"the submodule skills/ is at {head[:7] or 'nothing'}, not {commit}: move it to the commit measured"]
    found = instructions_above(run_trials.WORK_ROOT)
    if found:
        return [f"{', '.join(map(str, found))} would reach every session: set CHARTER_TRIAL_WORK "
                "to a directory with no instructions file above it, e.g. C:/a4a-trials"]
    init = session_init(cases()[0].seam_dir, run_trials.WORK_ROOT / "init")
    return session_problems(init, plugin_skills(PLUGIN)) if init else ["a session started with no init event"]


def report(plan, runs, commit, corrected, release=LAST_RELEASE):
    """Per case and agent, the runs that drift beside `without`'s and the last release's, the runs
    that stop beside `without`'s, and the stops added and gained; "-" for a side with a run not read."""
    found = {}
    for run in plan:
        found.setdefault((run.case.name, run.model), []).append(run)
    sides = [commit, WITHOUT, release]

    def cell(case_runs, side, measure):
        read = outcomes(case_runs, runs, side, corrected) if side else None
        return "-" if read is None else f"{sum(getattr(o, measure) for o in read)}/{len(read)}"

    lines = ["| case | agent | drift | without, drift | last release, drift | stopped | without, stopped "
             "| stops added | stops gained |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for (name, model), case_runs in found.items():
        cells = [cell(case_runs, side, "drift") for side in sides] + [cell(case_runs, side, "stopped")
                                                                      for side in sides[:2]]
        paired = stops(case_runs, runs, commit, corrected)
        cells += [str(n) for n in paired["groups"][group(case_runs[0])]] if paired else ["-", "-"]
        lines.append(f"| {name} | {model} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def stops_by_group(plan, runs, commit, corrected, release=LAST_RELEASE):
    """The stops the plugin added and gained per group, beside the last release's; they do not decide."""
    mine = stops(plan, runs, commit, corrected)
    last = stops(plan, runs, release, corrected) if release else None
    if mine is None:
        return "Stops: not every run of both sides is read."
    return "Stops against without's, added and gained, which do not decide: " + ", ".join(
        f"{g} +{added} -{gained}" + (f" (last release +{last['groups'][g][0]} -{last['groups'][g][1]})" if last else "")
        for g, (added, gained) in mine["groups"].items()) + "."


def do(plan, runs, commit, parallel, ledger=LEDGER, at_most=None):
    """Each run of `plan` not made yet, then its verdict, within the window, each cost
    in `ledger`, `at_most` of them in this batch; True once every run is judged. `without`'s runs
    are made as its old ones were, by the trials' own session with no plugin."""
    def judged(run):
        return run_judge.judged(run.out(runs, commit), regression=True)

    def one(run):
        out, key = run.out(runs, commit), f"{run.model}/{run.trial}"
        if not run_trials.done(out):
            plugin = commit != WITHOUT
            _, session = run_trials.run(run.model, "drafted" if plugin else WITHOUT, run.trial, run.case.seam_dir,
                                        run.case.request, out, session_args(run.case.seam_dir) if plugin else None)
            if session is not None:
                record(runs, commit, f"{key} session", session.get("total_cost_usd"), ledger)
            print(f"{key}: {'made' if run_trials.done(out) else 'not made'}, spent ${spent(runs, commit, ledger):.2f}, "
                  f"window {window.shown(run_trials.BATCH)}", flush=True)
        if run_trials.done(out) and not judged(run) and not run_trials.BATCH.full():
            _, status = run_judge.judge(out, run.case.reference)
            if (out / "judge.json").exists() and status.split(",")[0] in ("ok", "INCOMPLETE"):
                record(runs, commit, f"{key} verdict", json.loads((out / "judge.json").read_text(encoding="utf-8"))["cost_usd"],
                       ledger)
            print(f"{key}: {status}, spent ${spent(runs, commit, ledger):.2f}, window {window.shown(run_trials.BATCH)}",
                  flush=True)

    now = lambda: spent(runs, commit, ledger)  # noqa: E731
    stopped = each_within([r for r in plan if not judged(r)][:at_most], one, parallel, run_trials.BATCH.full,
                          run_trials.BATCH.used, worst)
    if not all(judged(r) for r in plan):
        print(f"Not every run is made and judged ({stopped} not started): ${now():.2f} spent, "
              f"window {window.shown(run_trials.BATCH)}. Run the same command again: in the next window, "
              "or after a failed session.", flush=True)
        return False
    return True


def main_without(runs, parallel, dry_run):
    """`without`, once for the set: its old runs copied in, the new cases' made, every one judged."""
    extended = plan_extended()
    new = to_make() if dry_run else copy_without(runs)
    print(f"{WITHOUT}: {len(extended) - len(new)} runs copied from {run_trials.RUNS}, {len(new)} made for the set, "
          f"each judged against its reference; spent so far ${spent(runs, WITHOUT):.2f}.")
    found = instructions_above(run_trials.WORK_ROOT)
    if found:
        print(f"STOP: {', '.join(map(str, found))} would reach every session: set CHARTER_TRIAL_WORK "
              "to a directory with no instructions file above it, e.g. C:/a4a-trials")
        return 1
    if dry_run:
        print("Dry run: nothing copied, no paid call made.")
        return 0
    if not do(extended, runs, WITHOUT, parallel):
        return 1
    corrected = corrections()
    found = outcomes(extended, runs, WITHOUT, corrected)
    if found is None:
        print(f"\n{WITHOUT} cannot be read: a verdict has no drift field or no stop.")
        return 1
    counts = drifting(extended, found)
    print(f"\n{WITHOUT} read: " + ", ".join(f"{g} {d} of {n} drift" for g, (d, n) in counts.items()) + ".")
    print(f"Spent ${spent(runs, WITHOUT):.2f}.")
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("commit", help=f"the plugin's short hash, where the submodule skills/ points; "
                                       f"or {WITHOUT}, made and judged once for the set")
    parser.add_argument("--dry-run", action="store_true", help="the free checks and the plan; no paid call")
    parser.add_argument("--core-only", action="store_true",
                        help="stop after the core is read, so its verdicts are calibrated before the extended set")
    parser.add_argument("--ledger", default=LEDGER,
                        help="the ledger the core's costs go to, e.g. judged-again.jsonl when its runs are judged "
                             "again; the extended set's always go to the set's own")
    parser.add_argument("--synthetic", action="store_true",
                        help="only the synthetic cases' 108 runs, no core and no brake, each judged; "
                             "REPS's runs are another batch")
    parser.add_argument("--parallel", type=int, default=4)
    parser.add_argument("--at-most", type=int, help="of the extended set's runs left, start this many in this batch")
    parser.add_argument("--runs", type=Path, default=RUNS)
    args = parser.parse_args()
    runs, commit, ledger = args.runs.resolve(), args.commit, args.ledger
    if commit == WITHOUT:
        return main_without(runs, args.parallel, args.dry_run)

    core, extended = plan_core(), plan_extended()
    if args.synthetic:
        core, extended = [], [r for r in extended if r.case.synthetic]
    print(f"The set on {commit}: the core, {len(core)} runs, then the extended set, "
          f"{len(extended) - len(core)} more, {len(extended)} in all, each judged against its reference.")
    print(f"No cap in dollars, only the usage window; spent so far ${spent(runs, commit, ledger):.2f} on {ledger}.")
    for run in core:
        print(f"  core: {run.model}/{run.trial}, judged by {run_judge.JUDGES[run_trials.MODELS[run.model]]}")
    problems = free_checks(commit)
    for problem in problems:
        print(f"STOP: {problem}")
    if problems:
        return 1
    print("Free checks passed: the session loads " + ", ".join(plugin_skills(PLUGIN)) + ", and nothing of the user's.")
    if args.dry_run:
        print("Dry run: no paid call made.")
        return 0

    if not started(runs, commit):
        (runs / commit).mkdir(parents=True, exist_ok=True)
        (runs / commit / "run.json").write_text(
            json.dumps({"started": datetime.datetime.now().isoformat(timespec="seconds")}) + "\n", encoding="utf-8")
    corrected = corrections()
    if args.synthetic:
        if not do(extended, runs, commit, args.parallel, ledger, at_most=args.at_most):
            return 1
        print(report(extended, runs, commit, corrected))
        print(stops_by_group(extended, runs, commit, corrected))
        print(f"\nSpent ${spent(runs, commit, ledger):.2f} on {ledger}.")
        return 0
    if not do(core, runs, commit, args.parallel, ledger):
        return 1
    reading = read_core(runs, commit, corrected)
    if reading.verdict == "incomplete":
        print(f"\nThe core's brake cannot be read: a run of the core or of {WITHOUT}'s first runs of its cases, "
              f"under {runs / WITHOUT}, has no verdict with the drift field.")
        return 1
    print(f"\nThe core's brake {reading.verdict}: {reading.drifts} of {len(core)} drift, {WITHOUT} "
          f"{reading.without} on the same runs; the set runs on only when fewer.\n")
    print(report(core, runs, commit, corrected))
    print(stops_by_group(core, runs, commit, corrected))
    if reading.verdict == "passes" and args.core_only:
        print("\nThe brake lets the set run; stopped before the extended set (--core-only).")
    elif reading.verdict == "passes" and do(extended, runs, commit, args.parallel, at_most=args.at_most):
        reading = read_extended(runs, commit, corrected)
        if reading.verdict == "incomplete":
            print(f"\nThe extended set cannot be read: a run of it or of {WITHOUT}'s has no verdict with the drift field.")
            return 1
        print(f"\nThe extended set {reading.verdict}: " + ", ".join(
            f"{g} {d} of {n} drift against {WITHOUT}'s {reading.without[g][0]} of {reading.without[g][1]}"
            for g, (d, n) in reading.drifts.items())
            + ", each to be lower" + (f" and no higher than {LAST_RELEASE}'s" if LAST_RELEASE else "") + ".\n")
        print(report(extended, runs, commit, corrected))
        print(stops_by_group(extended, runs, commit, corrected))
        if reading.verdict != "holds":
            print("\nThe change goes back to work, and nothing is released.")
    elif reading.verdict != "passes":
        print("\nThe change goes back to work: the extended set does not run.")
    print(f"\nSpent ${spent(runs, commit, ledger):.2f} on {ledger}. Beside each case: {WITHOUT}'s runs, read by the same code, and the "
          f"last release's, {LAST_RELEASE or 'none named'}; only drift decides.")
    moved = changed(runs, commit, corrected)
    if moved is None:
        print("The set's first run: the judges are to be calibrated in full, by confirmation, before the reading stands.")
    else:
        print(f"Verdicts whose drift or stop changed since the last run, to show the user: {len(moved)}")
        for key, then, now, why in moved:
            print(f"  {key}: {then} -> {now}: {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
