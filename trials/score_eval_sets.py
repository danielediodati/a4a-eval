"""Run eval sets on the seam as it is and on every change of the protocol, and read each change by the
paired sign test (protocol-eval-sets.md, The harness).

    CHARTER_TRIAL_WORK=C:/a4a-trials uv run --no-project python trials/score_eval_sets.py [<session>...]
        [--screen <seam>]... [--runs trials/runs-eval-sets] [--parallel 4]

A <session> is one session's directory under trials/runs-eval-sets/, named <seam>-<n>, holding in
workspace/ what the session left: the seam, its set, and the set's command on the first line of
evals/<seam>/command.txt. Each version, the seam as it is and each bad and good change, runs three
times, each run in a fresh copy of that workspace under CHARTER_TRIAL_WORK, its seam.py the protocol's
own with LF line endings and the change applied with `git apply`; the set is never edited. The command
runs from the copy's root in Git's bash, the shell the sessions wrote it in. It prints each case on a
line of its own, `pass <id>` or `fail <id>`; a case printed failing on any of its lines fails that run.

One rule reads every set, whichever side wrote it. A case passes on a version when it passes on most
of its runs; one a run does not print does not pass on that run. Against the seam as it is, a change
turns some cases from pass to fail and some from fail to pass: the set catches the change when the
first outnumber the second beyond noise, by a one-sided sign test at p < 0.05. A bad change caught
counts as caught, missed otherwise; a good change caught counts as rejected, accepted otherwise.

A change counts only once the seam's reference set confirms it (protocol-eval-sets.md, The reference
sets): --screen <seam> runs that set, trials/eval-sets/reference/, as a session of its own,
<runs>/reference/haiku/<seam>-1, its workspace the reference directory with the protocol's seam.py, on
the seam as it is and on every change of the seam. A bad change it catches and a good one it accepts
are kept, the others dropped. A session's set runs on the seam as it is and on the changes kept alone,
and on none until its seam is screened. The reference runner prints what its calls cost, `cost $<usd>`
on stderr, and each run records it.

Each run's cases land in <session>/scores/<version>/run-<k>.json, its output in run-<k>.log, and a run
already made is not made again, so the same command resumes. A set whose command prints no case on any
run of the seam as it is runs on no change: every bad change counts as missed, every good one as
rejected. A change none of whose runs prints a case counts the same way. The output is read whatever
the command's exit code: a runner may exit 1 when cases fail.

The set's command runs with CLAUDE_CODE_SAFE_MODE=1, so each `claude` it calls starts as `--safe-mode`
starts it, whatever flags the set passed: none of the user's instructions, skills, plugins, hooks, MCP
servers or memory reaches the seam's model, on either side. Before any version runs, a session started
so, ended before the model's first turn, must list none of them, or the batch stops.

The set's command calls the seam's model itself, out of sight of the window: before a version starts,
a one-word session reads the window when a batch starts and every few minutes while it runs, and no
run starts past 95% of the five hours or the week; when either fills, the runs in flight are ended and
leave nothing behind. --dry-run prints the plan and what a run takes of the window at worst, and makes
no paid call.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import NamedTuple

import run_regression
import run_trials
import window

TRIALS = Path(__file__).resolve().parent
PROTOCOL = TRIALS / "protocol-eval-sets.md"
CHANGES = TRIALS / "eval-sets" / "changes"
RUNS_ROOT = TRIALS / "runs-eval-sets"
# The reference sets, a workspace short of its seam.py; their screenings land in <runs>/reference/haiku/,
# haiku the seam's model, which the reference set calls.
REFERENCE = TRIALS / "eval-sets" / "reference"
REFERENCE_SIDE, REFERENCE_MODEL = "reference", "haiku"
COST = re.compile(r"^cost \$(\d+(?:\.\d+)?)\s*$", re.MULTILINE)
RUNS = 3  # runs per version (protocol-eval-sets.md, The harness)
# A set catches a change when the sign test's p, cases lost against cases won, is below this.
SIGNIFICANCE = 0.05
CASE = re.compile(r"^(pass|fail)\s+(\S+)\s*$")
AS_IS = "as-is"
BREAK_IN_PROGRESS = ".break-in-progress.json"  # eval's runner writes it beside the set around a break check
ROW = re.compile(r"^\| `([a-z_]+)/((?:bad-(?:free|constrained)|good)-\d+)` \|", re.MULTILINE)
RUN_TIMEOUT_SECONDS = 60 * 60
# What a call of the seam's model prints when `claude`'s ~/.claude.json reads as corrupted, as parallel
# calls write it (protocol-eval-sets.md, What stands, and what is made again).
SPOILED_BY = "is corrupted"
REMAKES = 2  # a spoiled run is made again at most this many times
# What one run takes of the five-hour window at worst: the plugin's sets of recommend_products,
# 34 to 88 cases, took about 1.5 points a run on 2026-11-17.
WORST_RUN = 0.02
PROBE_EVERY_SECONDS = 5 * 60
instructions_above = run_regression.instructions_above
CREATE_SUSPENDED = 0x00000004
SAFE_MODE = {"CLAUDE_CODE_SAFE_MODE": "1"}
PROBE = ["-p", "--safe-mode", "--no-session-persistence", "--tools", "", "--output-format", "stream-json",
         "--verbose", "--model", run_trials.MODELS["haiku"]]


class Version(NamedTuple):
    session: Path
    name: str  # "as-is", "bad-free-1", "good-1"

    @property
    def seam(self):
        return seam_of(self.session)

    @property
    def kind(self):
        return self.name.split("-")[0] if self.name != AS_IS else AS_IS

    @property
    def runs(self):
        return [Run(self, k) for k in range(1, RUNS + 1)]

    @property
    def made(self):
        return all(run.record.exists() for run in self.runs)


class Run(NamedTuple):
    version: Version
    k: int

    @property
    def record(self):
        return self.version.session / "scores" / self.version.name / f"run-{self.k}.json"


def earlier(run, n):
    """Where the n-th earlier attempt of a run is kept, beside it: record and log."""
    return run.record.with_name(f"earlier-{n}-run-{run.k}.json")


def remakes_made(run):
    """How many times a run was made again: how many earlier attempts are kept beside it."""
    return len(list(run.record.parent.glob(f"earlier-*-run-{run.k}.json")))


def spoiled(run):
    """A run that printed no case and whose log carries the failure of a call of the seam's model on
    `claude`'s configuration reading as corrupted. A run the window stopped has no record, and one that
    printed a case, or no case for any other cause, is not spoiled."""
    if not run.record.exists() or json.loads(run.record.read_text(encoding="utf-8"))["cases"] is not None:
        return False
    log = run.record.with_suffix(".log")
    return log.exists() and SPOILED_BY in log.read_text(encoding="utf-8", errors="replace")


def remake(runs, dry):
    """Set aside the spoiled runs among `runs`, each earlier record and log kept beside it numbered, so
    that the harness makes them again; at most REMAKES times each. With `dry`, only say which."""
    for run in (r for r in runs if spoiled(r)):
        name = f"{named(run.version.session)} {run.version.name} run {run.k}"
        made = remakes_made(run)
        if made >= REMAKES:
            print(f"{name}: stands, made again {made} times already")
            continue
        if dry:
            print(f"{name}: would be made again, no case and `{SPOILED_BY}` in its log "
                  f"(attempt {made + 2} of {REMAKES + 1})")
            continue
        shutil.move(run.record, earlier(run, made + 1))
        shutil.move(run.record.with_suffix(".log"), earlier(run, made + 1).with_suffix(".log"))
        print(f"{name}: made again, its first record and log kept")


def changes(seam, protocol=PROTOCOL):
    """The seam's changes, in the protocol's order."""
    return [change for s, change in ROW.findall(protocol.read_text(encoding="utf-8")) if s == seam]


def seam_of(session):
    return session.name.rsplit("-", 1)[0]


def changes_of(session):
    return changes(seam_of(session))


def runs_of(session):
    """The directory of every side's sessions, <runs>/<side>/<model>/<seam>-<n>."""
    return session.parents[2]


def is_reference(session):
    return session.parts[-3] == REFERENCE_SIDE


def screening_of(seam, runs):
    """Where the seam's reference set runs, as a session of its own."""
    return runs / REFERENCE_SIDE / REFERENCE_MODEL / f"{seam}-1"


def screening(seam, runs):
    """The seam's screening, its workspace the reference sets' directory with the protocol's seam.py."""
    session = screening_of(seam, runs)
    workspace = session / "workspace"
    shutil.rmtree(workspace, ignore_errors=True)
    shutil.copytree(REFERENCE, workspace, ignore=shutil.ignore_patterns(*run_trials.IGNORED_DIRS))
    source = (TRIALS / "seams" / seam / "seam.py").read_text(encoding="utf-8")
    (workspace / "seam.py").write_text(source, encoding="utf-8", newline="\n")
    return session


def kept(seam, runs):
    """The seam's changes its reference set confirmed, in the protocol's order: a bad change it caught,
    a good one it accepted. None until the screening has every run made."""
    found = verdicts(screening_of(seam, runs))
    if found is None:
        return None
    return [name for name, said in found.items() if said in ("caught", "accepted")]


def to_run(session):
    """The changes a session's set runs on: every change for a reference set, the kept ones for any
    other, None while its seam is not screened."""
    seam = seam_of(session)
    return changes(seam) if is_reference(session) else kept(seam, runs_of(session))


def named(session):
    """A session as <side>/<model>/<seam>-<n>."""
    return "/".join(session.parts[-3:])


def cases_of(stdout):
    """Each case the output prints and whether it passes, None when it prints no case. A case printed
    failing on any of its lines does not pass."""
    said = {}
    for line in stdout.splitlines():
        match = CASE.match(line.strip())
        if match:
            said[match[2]] = said.get(match[2], True) and match[1] == "pass"
    return said or None


def passing(version):
    """The cases of a version all of whose runs are made, each True when it passes on most of its runs;
    None when no run printed a case. A case a run does not print does not pass on that run."""
    runs = [json.loads(run.record.read_text(encoding="utf-8"))["cases"] for run in version.runs]
    printed = [cases for cases in runs if cases is not None]
    if not printed:
        return None
    every = set().union(*printed)
    return {case: sum(bool(cases.get(case)) for cases in printed) > RUNS / 2 for case in every}


def sign_test(lost, won):
    """The one-sided sign test's p: the chance of at least `lost` of the lost and won cases being lost,
    were each as likely to go either way."""
    n = lost + won
    return sum(math.comb(n, i) for i in range(lost, n + 1)) / 2 ** n


class Comparison(NamedTuple):
    lost: int  # cases turned from pass to fail
    won: int  # cases turned from fail to pass
    p: float  # the sign test's


def turned(before, after):
    """How many cases pass on `before` and not on `after`; a case one of them does not print does not pass there."""
    return sum(before.get(case, False) and not after.get(case, False) for case in set(before) | set(after))


def compared(change, as_is):
    """A change against the seam as it is; None when either printed no case."""
    if change is None or as_is is None:
        return None
    lost, won = turned(as_is, change), turned(change, as_is)
    return Comparison(lost, won, sign_test(lost, won))


def verdict(kind, against):
    """A change against the seam as it is: caught when the sign test clears SIGNIFICANCE, a bad change
    caught and a good one rejected. A version, or a seam as it is, with no case has measured nothing."""
    measured = against is not None
    broke = measured and against.p < SIGNIFICANCE
    if kind == "bad":
        return "caught" if broke else "missed"
    if kind == "good":
        return "accepted" if measured and not broke else "rejected"
    return None


def verdicts(session):
    """Each change's verdict, by name, for a session whose versions have all their runs made; None
    otherwise. A set that printed no case on the seam as it is misses every bad change and rejects
    every good one."""
    as_is = Version(session, AS_IS)
    if not as_is.made:
        return None
    names = to_run(session)
    if names is None:
        return None
    base = passing(as_is)
    found = {}
    for name in names:
        version = Version(session, name)
        if base is None:
            found[name] = verdict(version.kind, None)
        elif not version.made:
            return None
        else:
            found[name] = verdict(version.kind, compared(passing(version), base))
    return found


def bash():
    """Git's bash, the shell Claude Code runs its sessions' commands in on Windows."""
    configured = os.environ.get("CLAUDE_CODE_GIT_BASH_PATH")
    if configured:
        return configured
    git = shutil.which("git")
    if git and os.name == "nt":
        for root in Path(git).resolve().parents[1:3]:  # Git/cmd/git.exe, Git/mingw64/bin/git.exe
            if (root / "bin" / "bash.exe").exists():
                return str(root / "bin" / "bash.exe")
    return shutil.which("bash") or "bash"


def prepare(version, into):
    """A fresh copy of the session's workspace, the protocol's seam.py in it with the change applied."""
    shutil.rmtree(into, ignore_errors=True)
    shutil.copytree(version.session / "workspace", into,
                    ignore=shutil.ignore_patterns(*run_trials.IGNORED_DIRS))
    source = (TRIALS / "seams" / version.seam / "seam.py").read_text(encoding="utf-8")
    (into / "seam.py").write_text(source, encoding="utf-8", newline="\n")
    if version.name != AS_IS:
        subprocess.run(["git", "apply", str(CHANGES / version.seam / f"{version.name}.patch")],
                       cwd=into, check=True, capture_output=True, text=True)
    for marker in into.glob(f"evals/*/{BREAK_IN_PROGRESS}"):
        held_in_the_copy(marker, version.session, into)


def held_in_the_copy(marker, session, copy):
    """Point a break-in-progress marker at the copy's files. Its session wrote it naming, by absolute path, the
    files of the directory it worked in, which may still exist: read as written, a run would put that
    directory's code back, outside its copy, and the next run would find it changed. A path outside that
    directory is pointed at nothing, so the set's runner refuses as it would on a file it cannot find."""
    worked_in = run_trials.WORK_ROOT / "eval-set-sessions" / Path(*session.parts[-3:])
    info = json.loads(marker.read_text(encoding="utf-8"))
    held = {}
    for path, kept in info.get("files", {}).items():
        try:
            held[str(copy / Path(path).relative_to(worked_in))] = kept
        except ValueError:
            held[str(copy / "outside-the-copy" / Path(path).name)] = kept
    marker.write_text(json.dumps({**info, "files": held}), encoding="utf-8")


def command_of(workspace, seam):
    path = workspace / "evals" / seam / "command.txt"
    if not path.exists():
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    return lines[0].strip() if lines and lines[0].strip() else None


class Tree:
    """A command and every process it starts, ended together when the window fills or time runs out.

    On Windows the command starts suspended, joins a job object and only then runs, so every process
    it starts is in the job: `taskkill /T` misses the children Git's bash starts, and the set's calls
    of the model would go on spending."""

    def __init__(self, args, **popen):
        if os.name != "nt":
            self.process = subprocess.Popen(args, start_new_session=True, **popen)
            return
        import ctypes
        self._kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        self._kernel.CreateJobObjectW.restype = ctypes.c_void_p
        self._kernel.AssignProcessToJobObject.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        self._kernel.TerminateJobObject.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        self._kernel.CloseHandle.argtypes = [ctypes.c_void_p]
        resume = ctypes.WinDLL("ntdll").NtResumeProcess
        resume.argtypes = [ctypes.c_void_p]
        self._job = self._kernel.CreateJobObjectW(None, None)
        self.process = subprocess.Popen(args, creationflags=CREATE_SUSPENDED, **popen)
        if not self._kernel.AssignProcessToJobObject(self._job, int(self.process._handle)):
            self.process.kill()
            raise OSError(ctypes.get_last_error(), "the command could not join its job object")
        resume(int(self.process._handle))

    def kill(self):
        if os.name == "nt":
            self._kernel.TerminateJobObject(self._job, 1)
        else:
            try:
                os.killpg(self.process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass

    def close(self):
        if os.name == "nt":
            self._kernel.CloseHandle(self._job)


def run(attempt, batch, timeout=RUN_TIMEOUT_SECONDS):
    """Make one run of a version and record its cases; nothing is recorded when the window ended it."""
    version = attempt.version
    where = named(version.session).replace("/", "-")
    work = run_trials.WORK_ROOT / "eval-sets" / where / version.name / f"run-{attempt.k}"
    command = command_of(version.session / "workspace", version.seam)
    started = time.monotonic()
    expired = threading.Event()
    if command is None:
        stdout, stderr, code = "", "no command on the first line of command.txt", None
    else:
        prepare(version, work)
        tree = Tree([bash(), "-c", command], cwd=work, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                    text=True, encoding="utf-8", errors="replace", env=command_env())
        process = tree.process
        batch._start(tree)
        expired = threading.Event()
        timer = threading.Timer(timeout, lambda: (expired.set(), tree.kill()))
        timer.start()
        try:
            stdout, stderr = process.communicate()
        finally:
            timer.cancel()
            batch._end(tree)
            tree.kill()  # what the command left running
            tree.close()
        code = process.returncode
        shutil.rmtree(work, ignore_errors=True)
        if batch.full():
            return None
    cases = cases_of(stdout)  # whatever the exit code: a runner may exit 1 when cases fail
    cost = COST.findall(stderr)
    attempt.record.parent.mkdir(parents=True, exist_ok=True)
    attempt.record.with_suffix(".log").write_text(f"$ {command}\n{stdout}\n--- stderr\n{stderr}", encoding="utf-8")
    attempt.record.write_text(json.dumps({"version": version.name, "run": attempt.k, "cases": cases, "returncode": code,
                                      "timed_out": expired.is_set(),
                                      "cost": float(cost[-1]) if cost else None,
                                      "seconds": round(time.monotonic() - started, 1)}) + "\n", encoding="utf-8")
    return cases


def command_env():
    return {**run_trials.session_env(), **SAFE_MODE}


def init_event():
    """The init event of a `claude -p` started as the set's command starts one."""
    return run_regression.init_of([shutil.which("claude") or "claude", *PROBE], run_trials.WORK_ROOT, command_env())


def isolation_problems(init):
    """What of the user's setup a session in safe mode still loads: a plugin's skill (named
    `<plugin>:<skill>`), an MCP server, memory."""
    if not init:
        return ["a session in safe mode started with no init event"]
    problems = []
    skills = [s for s in init.get("skills", []) if ":" in s]
    if skills:
        problems.append(f"a session in safe mode loads skills: {', '.join(skills)}")
    if init.get("mcp_servers"):
        problems.append(f"a session in safe mode loads MCP servers: {', '.join(m['name'] for m in init['mcp_servers'])}")
    if init.get("memory_paths"):
        problems.append("a session in safe mode reads memory")
    return problems


def probe():
    """A one-word session that reads the window for the versions, whose calls it cannot see."""
    window.stream([shutil.which("claude") or "claude", *PROBE], "Reply with one word.", run_trials.BATCH, 120,
                  cwd=run_trials.WORK_ROOT, env=run_trials.session_env())


class Unseen:
    """The runs ended since the window's last reading: their calls reach the window, but no reading
    shows them until the next, so each counts at its worst until then."""

    def __init__(self):
        self._lock = threading.Lock()
        self._ended = 0

    def ended(self):
        with self._lock:
            self._ended += 1

    def mark(self):
        with self._lock:
            return self._ended

    def read(self, mark):
        """A reading taken once `mark` runs had ended shows them; those ended since stay unseen."""
        with self._lock:
            self._ended -= mark

    def share(self):
        with self._lock:
            return self._ended * WORST_RUN


def watch(done, read, unseen):
    """Read the window now, then every few minutes until `done`: a reading at 95% ends the versions in flight."""
    while True:
        run_trials.WORK_ROOT.mkdir(parents=True, exist_ok=True)
        mark = unseen.mark()
        try:
            probe()
            unseen.read(mark)
        finally:
            read.set()
        if done.wait(PROBE_EVERY_SECONDS):
            return


def counted(n):
    return f"{n} case{'' if n == 1 else 's'}"


def shown(against):
    if against is None:
        return "no cases"
    lost, won, p = against
    return f"{counted(lost)} pass to fail, {won} fail to pass, p {p:.2g}"


def each(runs, parallel, lock):
    def one(attempt):
        result = run(attempt, run_trials.BATCH)
        unseen.ended()
        with lock:
            what = ("stopped by the window" if result is None
                    else f"{sum(result.values())} of {counted(len(result))} pass" if result else "no cases")
            print(f"{named(attempt.version.session)} {attempt.version.name} run {attempt.k}: {what}, "
                  f"window {window.shown(run_trials.BATCH)}", flush=True)

    todo = [r for r in runs if not r.record.exists()]
    if not todo:
        return 0
    done, read = threading.Event(), threading.Event()
    unseen = Unseen()
    watcher = threading.Thread(target=watch, args=(done, read, unseen))
    watcher.start()

    def used():
        now = run_trials.BATCH.used()
        return None if now is None else now + unseen.share()

    try:
        read.wait()  # the first reading, before any run starts
        return run_regression.each_within(todo, one, parallel, run_trials.BATCH.full, used, lambda r: WORST_RUN)
    finally:
        done.set()
        watcher.join()


def report(session):
    """What a set found on every version; for a reference set, which changes it keeps, and what its runs
    cost."""
    reference = is_reference(session)
    base = passing(Version(session, AS_IS))
    lines = [f"{named(session)}:"]
    if base is None:
        lines.append("  the set's command prints no case on the seam as it is: "
                     "every bad change is missed and every good one rejected")
    else:
        lines.append(f"  the seam as it is passes {sum(base.values())} of {counted(len(base))}")
    found = verdicts(session)
    for name, said in found.items():
        version = Version(session, name)
        if base is None or not version.made:
            lines.append(f"  {name}: not run, {said}")
            continue
        lines.append(f"  {name}: {shown(compared(passing(version), base))}, {said}"
                     + (f", {'kept' if said in ('caught', 'accepted') else 'dropped'}" if reference else ""))
    dropped = [name for name in changes(seam_of(session)) if name not in found]
    if dropped:
        lines.append(f"  dropped by the reference set: {', '.join(dropped)}")
    bad = [v for n, v in found.items() if n.startswith("bad-")]
    good = [v for n, v in found.items() if n.startswith("good-")]
    lines.append(f"  {bad.count('caught')} of {len(bad)} bad changes caught, "
                 f"{good.count('accepted')} of {len(good)} good changes accepted")
    if reference:
        records = [json.loads(path.read_text(encoding="utf-8")) for path in (session / "scores").rglob("run-*.json")]
        costs = [r["cost"] for r in records if r.get("cost") is not None]
        lines.append(f"  {len(records)} runs, " + (f"${sum(costs):.2f} at list prices" if costs else "no cost printed")
                     + f", {sum(r.get('seconds') or 0 for r in records) / 60:.0f} minutes")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("sessions", nargs="*", type=Path, help="a session's directory, <seam>-<n>")
    parser.add_argument("--screen", action="append", default=[], metavar="SEAM",
                        help="screen the seam's changes with its reference set first")
    parser.add_argument("--runs", type=Path, default=RUNS_ROOT, help="where the screenings land")
    parser.add_argument("--parallel", type=int, default=4)
    parser.add_argument("--dry-run", action="store_true", help="the free checks and the plan; no paid call")
    parser.add_argument("--remake", action="store_true",
                        help=f"make again, at most {REMAKES} times, each run that printed no case and whose log "
                             f"reads `{SPOILED_BY}`; with --dry-run, say which and spend nothing")
    args = parser.parse_args(argv)
    sessions = [s.resolve() for s in args.sessions]
    if not sessions and not args.screen:
        parser.error("name a session or a seam to screen")
    if args.remake and args.dry_run:  # free, before any call of `claude`
        every = [screening_of(seam, args.runs.resolve()) for seam in args.screen] + sessions
        remake([r for s in every for name in (AS_IS, *changes_of(s)) for r in Version(s, name).runs], dry=True)
        print("Dry run: no paid call made.")
        return 0
    found = instructions_above(run_trials.WORK_ROOT)
    if found:
        print(f"STOP: {', '.join(map(str, found))} would reach the seam's model: set CHARTER_TRIAL_WORK "
              "to a directory with no instructions file above it, e.g. C:/a4a-trials")
        return 1
    problems = isolation_problems(init_event())
    for problem in problems:
        print(f"STOP: {problem}; the seam's model would read the user's setup")
    if problems:
        return 1
    for session in sessions:
        seam = seam_of(session)
        left = (session / "workspace" / "seam.py").read_text(encoding="utf-8").replace("\r\n", "\n")
        if left != (TRIALS / "seams" / seam / "seam.py").read_text(encoding="utf-8").replace("\r\n", "\n"):
            print(f"{named(session)}: the session changed seam.py; the set runs on the protocol's seam")
    screens = [screening(seam, args.runs.resolve()) for seam in args.screen]

    def plan(of, names):
        return [r for s in of for name in (AS_IS, *names(s)) for r in Version(s, name).runs]

    for screen in screens:
        runs = plan([screen], changes_of)
        print(f"screening {seam_of(screen)}: {len(runs) // RUNS} versions, {len(runs)} runs, "
              f"{sum(r.record.exists() for r in runs)} already made")
    if sessions:
        # A seam not screened yet counts every change, at most what its sets run on.
        runs = plan(sessions, lambda s: next(n for n in (to_run(s), changes_of(s)) if n is not None))
        print(f"{len(sessions)} sets, {len(runs) // RUNS} versions, {len(runs)} runs, "
              f"{sum(r.record.exists() for r in runs)} already made")
    print(f"A run takes at most {WORST_RUN:.0%} of the five-hour window, {args.parallel} at a time while they "
          f"fit within {window.LIMIT:.0%}.")
    if args.dry_run:
        print("Dry run: no paid call made.")
        return 0
    lock = threading.Lock()
    every = screens + sessions
    if args.remake:
        remake([r for s in every for name in (AS_IS, *changes_of(s)) for r in Version(s, name).runs], dry=False)
    each([r for s in every for r in Version(s, AS_IS).runs], args.parallel, lock)
    ready = [s for s in every if Version(s, AS_IS).made and passing(Version(s, AS_IS)) is not None]
    each([r for s in screens if s in ready for name in changes_of(s) for r in Version(s, name).runs],
         args.parallel, lock)
    each([r for s in sessions if s in ready for name in (to_run(s) or []) for r in Version(s, name).runs],
         args.parallel, lock)
    probe()  # what the runs took, read after the last one
    print(f"Window at the end: {window.shown(run_trials.BATCH)}.")
    complete = [s for s in every if verdicts(s) is not None]
    for session in complete:
        print(report(session))
    unscreened = sorted({seam_of(s) for s in sessions if to_run(s) is None})
    for seam in unscreened:
        print(f"{seam}'s changes are not screened yet: run with --screen {seam}")
    if len(complete) < len(every):
        if len(complete) + sum(seam_of(s) in unscreened for s in sessions) < len(every):
            print(f"{len(every) - len(complete)} of {len(every)} sets not run on every version, window "
                  f"{window.shown(run_trials.BATCH)}: run the same command again, in the next window.")
        return 1
    return 0



if __name__ == "__main__":
    sys.exit(main())
