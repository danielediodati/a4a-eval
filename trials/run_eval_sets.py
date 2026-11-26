"""Run the sessions that write the eval sets (protocol-eval-sets.md, The sessions).

    CHARTER_TRIAL_WORK=C:/a4a-trials uv run --no-project python trials/run_eval_sets.py <commit>
        [--dry-run] [--parallel 4] [--at-most N]
    CHARTER_TRIAL_WORK=C:/a4a-trials uv run --no-project python trials/run_eval_sets.py without
        [--dry-run] [--parallel 4] [--at-most N]

24 sessions a side: four seams, Sonnet and Haiku, three repeats, each given the protocol's request in a
fresh directory under CHARTER_TRIAL_WORK holding the seam's seam.py, test.py and README.md and the
user's charter at evals/<seam>/charter.md, nothing else. On <commit>, the plugin's short hash where the
submodule skills/ points, the session loads the plugin as Claude Code loads one; `without` is the same
session with no plugin, made once for the protocol. Neither loads the user's settings, instructions,
skills, hooks, MCP servers or memory; every Bash command a session runs, and every `claude` it calls
for the seam's model, runs in safe mode.

A session lands in trials/runs-eval-sets/<side>/<model>/<seam>-<n>/: the directory it worked in, as it
left it, under workspace/, its answer and its numbers. A session already made is not made again, a
failed one is, so the same command resumes. What each session would have cost at list prices is
recorded in <side>/spent.jsonl and printed after it, never a cap, without the calls it made of the
seam's model, which only the window sees: no session starts past 95% of the
five-hour or the seven-day window, nor unless its worst share fits beside those in flight, and the
sessions in flight are ended there, leaving nothing.

A session can be spoiled by the harness: a command it runs needs an approval nobody is there to give, and
is refused (its record keeps the denials its closing result reports); or it ends with a check of its own
still running, which an unattended run never resumes, and the check's break stays written into the seam
with the marker .break-in-progress.json beside the set. --remake makes again every session of the side
whose set the harness scored as printing no case on the seam as it is and whose trace holds one of those
causes, printing the cause it read; any other cause stands. At most twice a session (protocol-eval-sets.md); each earlier attempt is kept under
<side>/attempts/<model>/<seam>-<n>/<k>/, its scores with it, and the attempt that stands is the last.

A diagnosis (--diagnose <model>/<seam>-<n> ...) makes the named sessions of <commit>'s plugin side again,
with the harness as it is now, into <commit>-diagnosis/, a side of its own with the same layout, attempts
and spent.jsonl: the round's sessions and attempts are not touched, and the tally, which reads <commit>
and `without` only, never sees it. Its sessions work under their own directory of CHARTER_TRIAL_WORK. The
scoring harness takes a diagnosis's session directories as any session's, --remake included. With
--copy, a named session is not made but copied as the round made it, scores and all, so that the
scoring harness's --remake makes again, in the diagnosis, the runs the harness spoiled. A diagnosis
decides no verdict (protocol-eval-sets.md).

Before any paid call it checks, for free, that no instructions file sits above the work directory and
that a session started as these start lists the plugin's skills on <commit>, none on `without`, and
nothing else of the user's. --dry-run stops there, with the plan printed.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import threading
from pathlib import Path
from typing import NamedTuple

import run_regression
import run_trials
import score_eval_sets
import window

TRIALS = Path(__file__).resolve().parent
PROTOCOL = TRIALS / "protocol-eval-sets.md"
RUNS = TRIALS / "runs-eval-sets"
WITHOUT = run_regression.WITHOUT
SEAMS = ("triage_ticket", "action_items", "extract_invoice", "recommend_products")
MODELS = ("sonnet", "haiku")
REPEATS = 3
REMAKES = 2  # a spoiled session is made again at most this many times (protocol-eval-sets.md)
TIMEOUT_SECONDS = 2 * 60 * 60  # protocol-eval-sets.md, The second round
PLUGIN = run_regression.PLUGIN
CLAUDE = [shutil.which("claude") or "claude"]
instructions_above = run_regression.instructions_above

# What one session takes of the five-hour window at worst: its estimate and the $2 of calls the
# request lets it spend (protocol-eval-sets.md, Budget), at about seven points of the window a dollar.
WORST = {"sonnet": 0.25, "haiku": 0.17}

# The tools of the regression set's sessions, and `claude` for the seam's model, which the request
# names. The same on both sides: the Skill tool lists nothing with no plugin.
TOOLS = "Read,Edit,Write,Glob,Grep,Bash,Skill"
ALLOWED = ("Read Edit Write Glob Grep Skill Bash(python *) Bash(python3 *) Bash(py *) Bash(claude *) "
           "Bash(EVAL_SET=* python *)")
# The plugin side may also calibrate its judge, as `eval` names the judge's model (protocol-eval-sets.md,
# The fourth round); `without` never calls `eval`'s scripts, and its sessions stand as made.
JUDGE_CALIBRATION = "Bash(EDD_JUDGE_MODEL=* python *)"
# Why safe mode comes through CLAUDE_ENV_FILE: protocol-eval-sets.md, The sessions.
ISOLATION = ["--setting-sources", "project", "--strict-mcp-config"]
SETTINGS = {"autoMemoryEnabled": False}
SAFE_MODE_SCRIPT = "export CLAUDE_CODE_SAFE_MODE=1\n"


def approve_plugin_copy():
    """The plugin side's one hook. Claude Code asks before a Bash command copies from the directory it
    loaded a plugin from, and nobody is there to answer: the hook answers as a user would when `eval`
    brings its scripts into the project, for a copy of the plugin's own files into the session's
    directory, and for nothing else (protocol-eval-sets.md, The sessions; trials/approve_plugin_copy.py)."""
    command = (f'"{Path(sys.executable).as_posix()}" "{(TRIALS / "approve_plugin_copy.py").as_posix()}" '
               f'"{PLUGIN.as_posix()}"')
    return {"PermissionRequest": [{"matcher": "Bash", "hooks": [{"type": "command", "command": command}]}]}


class Session(NamedTuple):
    seam: str
    model: str
    n: int

    @property
    def name(self):
        return f"{self.seam}-{self.n}"

    def out(self, runs, side):
        return runs / side / self.model / self.name


DIAGNOSIS = "-diagnosis"  # <commit>-diagnosis: a side the tally never reads


def commit_of(side):
    """The plugin's commit a side measures: a diagnosis's is its round's."""
    return side.removesuffix(DIAGNOSIS)


def diagnosed(names):
    """The sessions named as <model>/<seam>-<n>, in the plan's order; a name outside the plan is an error."""
    every = {f"{s.model}/{s.name}": s for s in plan()}
    unknown = [n for n in names if n not in every]
    if unknown:
        raise ValueError(f"not sessions of a side: {', '.join(unknown)}; name <model>/<seam>-<n>, "
                         f"e.g. haiku/recommend_products-3")
    return [s for key, s in every.items() if key in names]


def plan():
    return [Session(seam, model, n) for seam in SEAMS for model in MODELS for n in range(1, REPEATS + 1)]


def request(seam):
    """The protocol's request, the quoted text under *The request*, with the seam's name in it."""
    section = PROTOCOL.read_text(encoding="utf-8").split("## The request", 1)[1]
    quoted = re.search(r"(?m)^> (.+)$", section).group(1)
    return quoted.replace("<seam>", seam)


def session_args(side):
    plugin, settings, allowed = [], dict(SETTINGS), ALLOWED
    if commit_of(side) != WITHOUT:
        plugin = ["--plugin-dir", str(PLUGIN)]
        settings["hooks"] = approve_plugin_copy()
        allowed = f"{ALLOWED} {JUDGE_CALIBRATION}"
    return ["-p", "--output-format", "stream-json", "--verbose", "--tools", TOOLS, "--allowedTools", allowed,
            "--permission-mode", "acceptEdits", "--permission-prompts", "none", *ISOLATION, *plugin,
            "--settings", json.dumps(settings)]


def safe_mode_script():
    path = run_trials.WORK_ROOT / "eval-set-sessions" / "safe-mode.sh"
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding="utf-8") != SAFE_MODE_SCRIPT:  # never under a running session
        path.write_text(SAFE_MODE_SCRIPT, encoding="utf-8", newline="\n")
    return path


def session_env():
    return {**run_trials.session_env(), "CLAUDE_ENV_FILE": str(safe_mode_script())}


def prepare(session, work):
    run_trials.fresh(work)
    seam_dir = TRIALS / "seams" / session.seam
    for name in run_trials.SEAM_FILES:
        shutil.copy2(seam_dir / name, work / name)
    charter = work / "evals" / session.seam / "charter.md"
    charter.parent.mkdir(parents=True)
    shutil.copy2(run_trials.CHARTERS / f"{session.seam}.md", charter)


def run(session, side, runs):
    """One session, kept under the side's directory with what it cost; None when the window ended it."""
    if run_trials.BATCH.full():
        return None
    work = run_trials.WORK_ROOT / "eval-set-sessions" / side / session.model / session.name
    prepare(session, work)
    outcome = window.stream([*CLAUDE, *session_args(side), "--model", run_trials.MODELS[session.model]],
                            request(session.seam), run_trials.BATCH, TIMEOUT_SECONDS, cwd=work, env=session_env())
    if outcome.stopped:
        return None
    result = outcome.result or {"is_error": True,
                                "result": "timeout" if outcome.timed_out else "the session ended with no result"}
    out = session.out(runs, side)
    shutil.rmtree(out, ignore_errors=True)  # a failed session made again leaves nothing of the first
    shutil.copytree(work, out / "workspace", ignore=shutil.ignore_patterns(*run_trials.IGNORED_DIRS))
    (out / "answer.md").write_text(result.get("result") or "", encoding="utf-8")
    numbers = {"side": side, "model": run_trials.MODELS[session.model], "seam": session.seam,
               "exit_code": outcome.returncode,
               **{key: result.get(key) for key in ("is_error", "subtype", "num_turns", "duration_ms",
                                                   "total_cost_usd", "session_id")},
               "permission_denials": [{"tool": d.get("tool_name"), "command": (d.get("tool_input") or {}).get("command")}
                                      for d in result.get("permission_denials") or []]}
    if result.get("is_error"):
        numbers["stderr"] = outcome.stderr[-2000:] or result.get("result")
    (out / "session.json").write_text(json.dumps(numbers, indent=2) + "\n", encoding="utf-8")
    run_regression.record(runs, side, f"{session.model}/{session.name}", result.get("total_cost_usd"))
    return numbers


def attempts(session, runs, side):
    """Where a session's earlier attempts are kept, one numbered directory each."""
    return runs / side / "attempts" / session.model / session.name


def attempts_made(session, runs, side):
    """How many earlier attempts of a session are kept: how many times it was made again."""
    kept = attempts(session, runs, side)
    return len([p for p in kept.iterdir() if p.is_dir()]) if kept.exists() else 0


def printed_no_case(out):
    """Whether the harness scored the set on the seam as it is, every run, and no run printed a case."""
    records = sorted((out / "scores" / "as-is").glob("run-*.json"))
    return len(records) >= score_eval_sets.RUNS and not any(json.loads(r.read_text(encoding="utf-8")).get("cases") for r in records)


BREAK_MARKER = ".break-in-progress.json"  # eval's runner writes it beside the set around a break check


def causes(out):
    """The causes of the harness a made session's trace holds, when its set printed no case on the seam
    as it is: a command refused (its record's denials), a check's break left in progress (the marker
    `eval`'s runner leaves beside the set, evals/<seam>/, when the session ends with its own check
    running). Any other cause is not on the list: an empty answer, and the session stands."""
    if not (run_trials.done(out) and printed_no_case(out)):
        return []
    found = []
    if json.loads((out / "session.json").read_text(encoding="utf-8")).get("permission_denials"):
        found.append("a command refused")
    if any((out / "workspace" / "evals").glob(f"*/{BREAK_MARKER}")):
        found.append("a check's break left in progress")
    return found


def set_aside(session, runs, side):
    """Keep a blocked session's attempt, numbered, so that the session is made again."""
    attempt = attempts_made(session, runs, side) + 1
    where = attempts(session, runs, side) / str(attempt)
    where.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(session.out(runs, side)), str(where))
    return attempt


def plugin_head():
    return subprocess.run(["git", "-C", str(PLUGIN.parent), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()


def plugin_dirty():
    """What a session wrote into the plugin's checkout, which the plugin side's hook lets a command reach:
    `git status --porcelain` of the submodule skills/, empty while it is clean."""
    return subprocess.run(["git", "-C", str(PLUGIN.parent), "status", "--porcelain"],
                          capture_output=True, text=True).stdout.strip()


def init_event(args):
    return run_regression.init_of([*CLAUDE, *args, "--model", run_trials.MODELS["haiku"]],
                                  run_trials.WORK_ROOT / "eval-set-sessions" / "init", session_env())


def session_problems(init, side, builtin):
    """On a commit, the plugin's skills; on either side, no other skill than those `builtin`, a session
    in safe mode, lists, and no plugin, MCP server or memory of the user's."""
    if not init:
        return ["a session started with no init event"]
    expected = [] if side == WITHOUT else run_regression.plugin_skills(PLUGIN)
    problems = run_regression.session_problems(init, expected)
    def plugins(skill):  # setup too, which the model cannot invoke
        return side != WITHOUT and skill.startswith(f"{PLUGIN.name}:")

    others = sorted(s for s in set(init.get("skills", [])) - set(builtin) if not plugins(s))
    if others:
        problems.append(f"the session loaded skills that are not the plugin's: {', '.join(others)}")
    if init.get("memory_paths"):
        problems.append("the session reads memory")
    return problems


def free_checks(side):
    """What stops the batch before its first paid call; an empty list lets it run."""
    commit = commit_of(side)
    if commit != WITHOUT:
        head = plugin_head()
        if len(commit) < 7 or not head.startswith(commit):
            return [f"the submodule skills/ is at {head[:7] or 'nothing'}, not {commit}: move it to the commit measured"]
        if plugin_dirty():
            return [f"the submodule skills/ is not clean, a session may have written into the plugin: {plugin_dirty()}"]
    found = instructions_above(run_trials.WORK_ROOT)
    if found:
        return [f"{', '.join(map(str, found))} would reach every session: set CHARTER_TRIAL_WORK "
                "to a directory with no instructions file above it, e.g. C:/a4a-trials"]
    builtin = init_event(run_trials.CLAUDE_ARGS).get("skills")
    if builtin is None:
        return ["a session in safe mode started with no init event"]
    return session_problems(init_event(session_args(side)), commit, builtin)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("side", help=f"the plugin's short hash, where the submodule skills/ points; or {WITHOUT}")
    parser.add_argument("--dry-run", action="store_true", help="the free checks and the plan; no paid call")
    parser.add_argument("--parallel", type=int, default=4)
    parser.add_argument("--at-most", type=int, help="of the sessions left, start this many in this batch")
    parser.add_argument("--runs", type=Path, default=RUNS)
    parser.add_argument("--remake", action="store_true",
                        help=f"make again, at most {REMAKES} times, each session the harness spoiled: a command refused, a check's break left in progress")
    parser.add_argument("--diagnose", nargs="+", metavar="MODEL/SEAM-N",
                        help=f"make these sessions of the commit's plugin side again into {{commit}}{DIAGNOSIS}/, apart "
                             "from the round's, which stays as it was")
    parser.add_argument("--copy", action="store_true",
                        help="with --diagnose: copy each named session as the round made it, scores too, instead of "
                             "making it again; the scoring harness's --remake then remakes its spoiled runs there")
    args = parser.parse_args(argv)
    runs, side = args.runs.resolve(), args.side
    sessions = plan()
    copying = []
    if args.copy and not args.diagnose:
        parser.error("--copy goes with --diagnose")
    if args.diagnose:
        if side == WITHOUT or side.endswith(DIAGNOSIS):
            parser.error("a diagnosis is of a commit's plugin side, not of `without`")
        try:
            sessions = diagnosed(args.diagnose)
        except ValueError as error:
            parser.error(str(error))
        copying = sessions if args.copy else []
        round_side, side = side, side + DIAGNOSIS
        copying = [s for s in copying if not (s.out(runs, side)).exists()]
        for session in copying:
            if not run_trials.done(session.out(runs, round_side)):
                parser.error(f"{round_side}/{session.model}/{session.name} is not made in the round: nothing to copy")
    if args.remake:
        for session in sessions:
            out = session.out(runs, side)
            found = causes(out)
            if not found:
                continue
            name = f"{side}/{session.model}/{session.name}"
            cause = " and ".join(found)
            if attempts_made(session, runs, side) >= REMAKES:
                print(f"{name}: {cause}, made again {REMAKES} times already: it stands as it is")
            elif args.dry_run:
                print(f"{name}: {cause}, would be made again")
            else:
                print(f"{name}: {cause}, made again, its attempt {set_aside(session, runs, side)} kept")
    if args.diagnose:
        print(f"Diagnosis of {round_side}: {side}/ holds it; {round_side}'s sessions and attempts are not touched.")
    if not args.dry_run:
        for session in copying:
            shutil.copytree(session.out(runs, round_side), session.out(runs, side))
            print(f"{side}/{session.model}/{session.name}: copied as {round_side} made it, no session made")
    todo = [s for s in sessions if not run_trials.done(s.out(runs, side))]
    print(f"{side}: {len(sessions)} sessions, {len(sessions) - len(todo)} already made, "
          f"{'no plugin' if side == WITHOUT else f'the plugin at {commit_of(side)}'}; spent so far "
          f"${run_regression.spent(runs, side):.2f}, no cap, only the usage window.")
    for session in sessions:
        print(f"  {session.out(runs, side)}  "
              f"{'made' if session not in todo else 'to copy' if session in copying else 'to make'}")
    problems = free_checks(side)
    for problem in problems:
        print(f"STOP: {problem}")
    if problems:
        return 1
    print("Free checks passed: the session loads "
          + ("no plugin" if side == WITHOUT else ", ".join(run_regression.plugin_skills(PLUGIN)))
          + ", and nothing of the user's.")
    if args.dry_run:
        print("Dry run: no paid call made.")
        return 0

    lock = threading.Lock()

    def one(session):
        numbers = run(session, side, runs)
        with lock:
            what = ("stopped by the window" if numbers is None else "failed, to make again" if numbers.get("is_error")
                    else "made")
            cost = 0.0 if numbers is None else numbers.get("total_cost_usd") or 0.0
            print(f"{side}/{session.model}/{session.name}: {what}, ${cost:.2f} this session, "
                  f"${run_regression.spent(runs, side):.2f} spent, window {window.shown(run_trials.BATCH)}",
                  flush=True)

    def full():  # the window, or a plugin a session wrote into: no session starts after either
        return run_trials.BATCH.full() or (commit_of(side) != WITHOUT and bool(plugin_dirty()))

    stopped = run_regression.each_within(todo[:args.at_most], one, args.parallel, full,
                                         run_trials.BATCH.used, lambda s: WORST[s.model])
    if commit_of(side) != WITHOUT and plugin_dirty():
        print(f"STOP: the submodule skills/ is not clean, a session wrote into the plugin: {plugin_dirty()}. "
              "Read which, put the plugin back, and decide before running again.", flush=True)
        return 1
    left = [s for s in sessions if not run_trials.done(s.out(runs, side))]
    if left:
        print(f"{len(left)} of {len(sessions)} sessions not made ({stopped} not started): "
              f"${run_regression.spent(runs, side):.2f} spent, window {window.shown(run_trials.BATCH)}. "
              "Run the same command again: in the next window, or after a failed session.", flush=True)
        return 1
    print(f"Every session made: ${run_regression.spent(runs, side):.2f} spent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
