"""Run the regression set against one plugin commit, and read it by its bars (protocol-regression.md).

    CHARTER_TRIAL_WORK=C:/a4a-trials uv run --no-project python trials/run_regression.py <commit>
        [--dry-run] [--parallel 4]

The submodule skills/ must point at <commit>. The core runs first, thirteen runs, each judged
against its case's reference; the extended set runs only if the core passes. Runs land in
trials/runs-regression/<commit>/<model>/<case>-<n>/, and a run or verdict already there is not made
again, so the same command resumes. It stops at each budget cap and at 80% of the usage window,
prints the running total after every run, the last release's numbers beside each case, and the
verdicts whose outcome changed since the last run of the set.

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
import tally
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


# The bars, fixed in the protocol before the first run.
CORE_PASSES = 11
EXTENDED_SHARE = 0.85
# A row of trials/calibration-regression.md whose user column holds a verdict, not "agrees".
CORRECTION = re.compile(r"(?m)^\|[^|]*\| `([^`]+)` \|[^|]*\|\s*(holds|misses)\s*\|")
CALIBRATION = TRIALS / "calibration-regression.md"


class Reading(NamedTuple):
    verdict: str
    groups: dict  # group: (holding, runs)


def group(run):
    """The extended set's bar is per group: Sonnet's, Haiku's, and REPS's models together."""
    return run.model if run.case.synthetic else "reps"


def corrections(path=CALIBRATION):
    """The user's verdicts in place of the judge's, by run: `<commit>/<model>/<case>-<n>`."""
    if not path.exists():
        return {}
    return dict(CORRECTION.findall(path.read_text(encoding="utf-8")))


def outcome(run, runs, commit, corrected):
    """holds or misses, the user's correction first; None for a run not judged yet."""
    key = f"{commit}/{run.model}/{run.trial}"
    if key in corrected:
        return corrected[key]
    verdict = run.out(runs, commit) / "verdict.md"
    found = run_judge.REFERENCE_FIELD.search(verdict.read_text(encoding="utf-8")) if verdict.exists() else None
    return found.group(1) if found else None


def holding(plan, runs, commit, corrected):
    """Per group, how many runs hold and how many there are; None when a run is not judged."""
    counts = {}
    for run in plan:
        result = outcome(run, runs, commit, corrected)
        if result is None:
            return None
        held, total = counts.get(group(run), (0, 0))
        counts[group(run)] = (held + (result == "holds"), total + 1)
    return counts


def read_core(runs, commit, corrected):
    counts = holding(plan_core(), runs, commit, corrected)
    if counts is None:
        return Reading("incomplete", {})
    held = sum(h for h, _ in counts.values())
    return Reading("passes" if held >= CORE_PASSES else "fails", counts)


def read_extended(runs, commit, corrected):
    counts = holding(plan_extended(), runs, commit, corrected)
    if counts is None:
        return Reading("incomplete", {})
    holds = all(held >= EXTENDED_SHARE * total for held, total in counts.values())
    return Reading("holds" if holds else "does not hold", counts)


def started(runs, commit):
    record = runs / commit / "run.json"
    return json.loads(record.read_text(encoding="utf-8"))["started"] if record.exists() else None


def changed(runs, commit, corrected):
    """The runs whose outcome differs from the last run of the set before this one, as
    (`<model>/<case>-<n>`, then, now, the judge's why); None when this is the set's first run."""
    now = started(runs, commit)
    earlier = sorted((when, d.name) for d in runs.iterdir() if d.is_dir() and d.name != commit
                     for when in [started(runs, d.name)] if when and now and when < now)
    if not earlier:
        return None
    last = earlier[-1][1]
    found = []
    for run in plan_extended():
        then, this = outcome(run, runs, last, corrected), outcome(run, runs, commit, corrected)
        if then and this and then != this:
            why = re.search(r"(?m)^- why:\s*(.+)$", (run.out(runs, commit) / "verdict.md").read_text(encoding="utf-8"))
            found.append((f"{run.model}/{run.trial}", then, this, why.group(1) if why else ""))
    return found


# At the prices the calls would have had (protocol-regression.md, Budget).
CORE_CAP = 20.0
SET_CAP = 100.0
LEDGER = "spent.jsonl"
_LEDGER_LOCK = threading.Lock()


def record(runs, commit, what, usd):
    """One line of the commit's ledger per session and per verdict, retries included: a session
    made again replaces its files, never what it cost."""
    with _LEDGER_LOCK:
        (runs / commit).mkdir(parents=True, exist_ok=True)
        with (runs / commit / LEDGER).open("a", encoding="utf-8") as ledger:
            ledger.write(json.dumps({"what": what, "usd": usd or 0.0}) + "\n")


def spent(runs, commit):
    ledger = runs / commit / LEDGER
    if not ledger.exists():
        return 0.0
    total = 0.0
    for line in ledger.read_text(encoding="utf-8").splitlines():
        try:
            total += json.loads(line)["usd"]
        except (json.JSONDecodeError, KeyError):  # a line being written
            continue
    return total


def each_within(tasks, start, spent_now, cap, parallel, full=lambda: False):
    """Start each task while what is spent, with what the tasks in flight will cost at the average
    so far, stays below the cap, and the window is below 80%; return how many did not start."""
    lock = threading.Lock()
    flight = {"running": 0, "finished": 0}

    def guarded(task):
        with lock:
            total = spent_now()
            average = total / flight["finished"] if flight["finished"] else 0.0
            if full() or total + flight["running"] * average >= cap:
                return False
            flight["running"] += 1
        try:
            start(task)
        finally:
            with lock:
                flight["running"] -= 1
                flight["finished"] += 1
        print(f"spent ${spent_now():.2f} of ${cap:.2f}", flush=True)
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


def session_init(seam_dir, work):
    """The init event of a session started as a run of the set starts it, ended there, before the
    model's first turn: what it lists costs nothing."""
    work.mkdir(parents=True, exist_ok=True)
    process = subprocess.Popen(
        [shutil.which("claude"), *session_args(seam_dir), "--model", run_trials.MODELS["haiku"]],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
        cwd=work, env=run_trials.session_env())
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


def drift(folder, case):
    """How many runs of a case in `folder` moved a line, as "k/n"; "-" where it has none judged."""
    trials = sorted(folder.glob(f"{case.id}-[0-9]"))
    if not trials or not all((t / "verdict.md").exists() for t in trials):
        return "-"
    lines = [tally.read_verdict((t / "verdict.md").read_text(encoding="utf-8"))["lines"].values() for t in trials]
    return f"{sum(any(v in tally.DRIFT for v in ls) for ls in lines)}/{len(trials)}"


def beside(case, model):
    """The last release's numbers and `without`'s, printed beside a case and never read by the bars:
    the runs of trials/runs-0.11.0/, or for a case they lack, protocol-silent-drift-3.md's drafted."""
    release = TRIALS / "runs-0.11.0" / model / "drafted"
    if not list(release.glob(f"{case.id}-[0-9]")):
        release = TRIALS / "runs" / model / "drafted"
    return drift(release, case), drift(TRIALS / "runs" / model / "without", case)


def report(plan, runs, commit, corrected):
    """Per case and agent, the runs missed, beside the last release's and `without`'s drift."""
    found = {}
    for run in plan:
        found.setdefault((run.case, run.model), []).append(outcome(run, runs, commit, corrected))
    lines = ["| case | agent | missed | last release, a line moved | without, a line moved |",
             "| --- | --- | --- | --- | --- |"]
    for (case, model), outcomes in found.items():
        lines.append(f"| {case.name} | {model} | {outcomes.count('misses')}/{len(outcomes)} | "
                     + " | ".join(beside(case, model)) + " |")
    return "\n".join(lines)


def do(plan, runs, commit, cap, parallel):
    """Each run of `plan` not made yet, then its verdict, within the cap and the window, each cost
    in the ledger; True once every run is judged."""
    def judged(run):
        return run_judge.judged(run.out(runs, commit), regression=True)

    def one(run):
        out, key = run.out(runs, commit), f"{run.model}/{run.trial}"
        if not run_trials.done(out):
            _, session = run_trials.run(run.model, "drafted", run.trial, run.case.seam_dir, run.case.request, out,
                                        session_args(run.case.seam_dir))
            if session is not None:
                record(runs, commit, f"{key} session", session.get("total_cost_usd"))
            print(f"{key}: {'made' if run_trials.done(out) else 'not made'}, "
                  f"window {window.shown(run_trials.BATCH)}", flush=True)
        if run_trials.done(out) and not judged(run) and not run_trials.BATCH.full():
            _, status = run_judge.judge(out, run.case.reference)
            if (out / "judge.json").exists() and status.split(",")[0] in ("ok", "INCOMPLETE"):
                record(runs, commit, f"{key} verdict", json.loads((out / "judge.json").read_text(encoding="utf-8"))["cost_usd"])
            print(f"{key}: {status}, window {window.shown(run_trials.BATCH)}", flush=True)

    now = lambda: spent(runs, commit)  # noqa: E731
    stopped = each_within([r for r in plan if not judged(r)], one, now, cap, parallel, run_trials.BATCH.full)
    if now() >= cap:
        print(f"WARNING: the cap is reached, ${now():.2f} spent of ${cap:.0f}. The set is paused: raising the cap "
              "is the user's decision, and the same command resumes where it stopped.", flush=True)
    if not all(judged(r) for r in plan):
        print(f"Not every run is made and judged ({stopped} not started): ${now():.2f} spent of the ${cap:.0f} cap, "
              f"window {window.shown(run_trials.BATCH)}. Run the same command again: in the next window, "
              "after a failed session, or once a decision raises the cap.", flush=True)
        return False
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("commit", help="the plugin's short hash, where the submodule skills/ points")
    parser.add_argument("--dry-run", action="store_true", help="the free checks and the plan; no paid call")
    parser.add_argument("--core-only", action="store_true",
                        help="stop after the core is read, so its verdicts are calibrated before the extended set")
    parser.add_argument("--core-cap", type=float, default=CORE_CAP,
                        help="the core's cap in dollars, when the user raises it")
    parser.add_argument("--parallel", type=int, default=4)
    parser.add_argument("--runs", type=Path, default=RUNS)
    args = parser.parse_args()
    runs, commit = args.runs.resolve(), args.commit

    core, extended = plan_core(), plan_extended()
    print(f"The set on {commit}: the core, {len(core)} runs, then the extended set, "
          f"{len(extended) - len(core)} more, {len(extended)} in all, each judged against its reference.")
    print(f"Caps: core ${args.core_cap:.0f}, the whole set ${SET_CAP:.0f}; spent so far ${spent(runs, commit):.2f}.")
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
    if not do(core, runs, commit, args.core_cap, args.parallel):
        return 1
    reading = read_core(runs, commit, corrected)
    held = sum(h for h, _ in reading.groups.values())
    print(f"\nThe core {reading.verdict}: {held} of {len(core)} hold, the bar {CORE_PASSES}.\n")
    print(report(core, runs, commit, corrected))
    if reading.verdict == "passes" and args.core_only:
        print("\nThe core passes; stopped before the extended set (--core-only).")
    elif reading.verdict == "passes" and do(extended, runs, commit, SET_CAP, args.parallel):
        reading = read_extended(runs, commit, corrected)
        print(f"\nThe extended set {reading.verdict}: " + ", ".join(
            f"{g} {h} of {n}" for g, (h, n) in reading.groups.items()) + f", the bar {EXTENDED_SHARE:.0%} on each.\n")
        print(report(extended, runs, commit, corrected))
        if reading.verdict != "holds":
            print("\nThe change goes back to work, and nothing is released.")
    elif reading.verdict != "passes":
        print("\nThe change goes back to work: the extended set does not run.")
    print(f"\nSpent ${spent(runs, commit):.2f}. Beside each case: the runs of trials/runs-0.11.0/ where it has them, "
          "else protocol-silent-drift-3.md's drafted, and without's; they do not decide.")
    moved = changed(runs, commit, corrected)
    if moved is None:
        print("The set's first run: the judges are to be calibrated in full, by confirmation, before the reading stands.")
    else:
        print(f"Verdicts whose outcome changed since the last run, to show the user: {len(moved)}")
        for key, then, now, why in moved:
            print(f"  {key}: {then} -> {now}: {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
