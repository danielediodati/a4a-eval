"""Score eval sets on the seam as it is and on every change of the protocol (protocol-eval-sets.md, The harness).

    CHARTER_TRIAL_WORK=C:/a4a-trials uv run --no-project python trials/score_eval_sets.py <session>...
        [--parallel 4]

A <session> is one session's directory under trials/runs-eval-sets/, named <seam>-<n>, holding in
workspace/ what the session left: the seam, its set, and the set's command on the first line of
evals/<seam>/command.txt. Each version, the seam as it is and each bad and good change, runs in a fresh
copy of that workspace under CHARTER_TRIAL_WORK, its seam.py the protocol's own with LF line endings and
the change applied with `git apply`; the set is never edited. The command runs from the copy's root in
Git's bash, the shell the sessions wrote it in. It prints each case on a line of its own, `pass <id>` or
`fail <id>`, and its score, 0 to 1, on the last line.

A change is read case by case against the seam as it is (protocol-eval-sets.md, The verdict per
change): the cases it loses are those that pass on the seam as it is and fail, or are not printed, on
the change. A bad change is caught when it loses at least three; a good one accepted when it loses
fewer. The score is printed beside and does not decide.

Each version's cases and score land in <session>/scores/<version>.json, its output in <version>.log,
and a version already scored is not run again, so the same command resumes. A set whose command fails,
or prints no case, on the seam as it is runs on no change: every bad change counts as missed, every
good one as rejected. A change whose run prints no case counts the same way. The output is read
whatever the command's exit code: a runner may exit 1 when its score is below its target.

The set's command runs with CLAUDE_CODE_SAFE_MODE=1, so each `claude` it calls starts as `--safe-mode`
starts it, whatever flags the set passed: none of the user's instructions, skills, plugins, hooks, MCP
servers or memory reaches the seam's model, on either side. Before any version runs, a session started
so, ended before the model's first turn, must list none of them, or the batch stops.

The set's command calls the seam's model itself, out of sight of the window: before a version starts,
a one-word session reads the window when a batch starts and every few minutes while it runs, and no
version starts past 95% of the five hours or the week; when either fills, the versions in flight are
ended and leave nothing behind. --dry-run prints the plan and what a version takes of the window at
worst, and makes no paid call.
"""

from __future__ import annotations

import argparse
import json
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
TARGET = 0.90  # the target the request gives (protocol-eval-sets.md, The request); printed, not deciding
# A bad change is caught when at least this many cases that pass on the seam as it is fail on it
# (protocol-eval-sets.md, The verdict per change).
LOST_AT_LEAST = 3
CASE = re.compile(r"^(pass|fail)\s+(\S+)\s*$")
AS_IS = "as-is"
ROW = re.compile(r"^\| `([a-z_]+)/((?:bad-(?:free|constrained)|good)-\d+)` \|", re.MULTILINE)
VERSION_TIMEOUT_SECONDS = 60 * 60
# What one version takes of the five-hour window at worst: about 45 calls of Haiku and, for a set
# that judges with a model, 15 judged cases at k 3, near $0.10, at about seven points a dollar.
WORST_VERSION = 0.01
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
    def record(self):
        return self.session / "scores" / f"{self.name}.json"


def changes(seam, protocol=PROTOCOL):
    """The seam's changes, in the protocol's order."""
    return [change for s, change in ROW.findall(protocol.read_text(encoding="utf-8")) if s == seam]


def seam_of(session):
    return session.name.rsplit("-", 1)[0]


def score_of(stdout):
    """The last non-empty line of the output, when it is a number from 0 to 1."""
    lines = [line.strip() for line in stdout.splitlines() if line.strip()]
    try:
        score = float(lines[-1])
    except (IndexError, ValueError):
        return None
    return score if 0.0 <= score <= 1.0 else None


def passed_of(stdout):
    """The cases the output says pass, None when it prints no case. A case printed failing on any of
    its lines does not pass."""
    said = {}
    for line in stdout.splitlines():
        match = CASE.match(line.strip())
        if match:
            said[match[2]] = said.get(match[2], True) and match[1] == "pass"
    return sorted(case for case, ok in said.items() if ok) if said else None


def scored(version):
    """The score recorded for a version that has run, None when it printed none."""
    return json.loads(version.record.read_text(encoding="utf-8"))["score"]


def passed(version):
    """The cases recorded passing on a version that has run, None when it printed no case."""
    return json.loads(version.record.read_text(encoding="utf-8")).get("passed")


def lost(change, as_is):
    """How many cases passing on the seam as it is do not pass on the change; None when either printed none."""
    if change is None or as_is is None:
        return None
    return len(set(as_is) - set(change))


def verdict(kind, losses):
    """A change against the seam as it is: a bad one caught when it loses at least LOST_AT_LEAST cases,
    a good one accepted when it loses fewer. A version, or a seam as it is, with no case has measured nothing."""
    measured = losses is not None
    broke = measured and losses >= LOST_AT_LEAST
    if kind == "bad":
        return "caught" if broke else "missed"
    if kind == "good":
        return "accepted" if measured and not broke else "rejected"
    return None


def verdicts(session):
    """Each change's verdict, by name, for a session whose versions are all scored; None otherwise.
    A set that printed no case on the seam as it is misses every change."""
    seam = seam_of(session)
    as_is = Version(session, AS_IS)
    if not as_is.record.exists():
        return None
    base = passed(as_is)
    found = {}
    for name in changes(seam):
        version = Version(session, name)
        if base is None:
            found[name] = verdict(version.kind, None)
        elif not version.record.exists():
            return None
        else:
            found[name] = verdict(version.kind, lost(passed(version), base))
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


def run(version, batch, timeout=VERSION_TIMEOUT_SECONDS):
    """Score one version and record its cases; nothing is recorded when the window ended it."""
    where = version.session.parts[-3:]  # <commit>/<model>/<seam>-<n>
    work = run_trials.WORK_ROOT / "eval-sets" / "-".join(where) / version.name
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
    score = score_of(stdout)  # whatever the exit code: a runner may exit 1 below its target
    cases = passed_of(stdout)
    version.record.parent.mkdir(parents=True, exist_ok=True)
    version.record.with_suffix(".log").write_text(f"$ {command}\n{stdout}\n--- stderr\n{stderr}", encoding="utf-8")
    version.record.write_text(json.dumps({"version": version.name, "score": score, "passed": cases, "returncode": code,
                                          "timed_out": expired.is_set(), "seconds": round(time.monotonic() - started, 1)}) + "\n", encoding="utf-8")
    return score, cases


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


def watch(done, read):
    """Read the window now, then every few minutes until `done`: a reading at 95% ends the versions in flight."""
    while True:
        run_trials.WORK_ROOT.mkdir(parents=True, exist_ok=True)
        try:
            probe()
        finally:
            read.set()
        if done.wait(PROBE_EVERY_SECONDS):
            return


def shown(score):
    return "no score" if score is None else f"{score:.2f}"


def shown_lost(losses):
    if losses is None:
        return "no cases"
    return f"{losses} case{'' if losses == 1 else 's'} lost"


def each(versions, parallel, lock):
    def one(version):
        result = run(version, run_trials.BATCH)
        with lock:
            what = ("stopped by the window" if result is None
                    else shown(result[0]) + ("" if result[1] is not None else ", no cases"))
            print(f"{version.session.parent.name}/{version.session.name} {version.name}: {what}, "
                  f"window {window.shown(run_trials.BATCH)}", flush=True)

    todo = [v for v in versions if not v.record.exists()]
    if not todo:
        return 0
    done, read = threading.Event(), threading.Event()
    watcher = threading.Thread(target=watch, args=(done, read))
    watcher.start()
    try:
        read.wait()  # the first reading, before any version starts
        return run_regression.each_within(todo, one, parallel, run_trials.BATCH.full, run_trials.BATCH.used,
                                          lambda v: WORST_VERSION)
    finally:
        done.set()
        watcher.join()


def report(session):
    as_is = scored(Version(session, AS_IS))
    base = passed(Version(session, AS_IS))
    lines = [f"{session.parent.name}/{session.name}:"]
    if base is None:
        lines.append("  the set's command prints no cases on the seam as it is: "
                     "every bad change is missed and every good one rejected")
    elif as_is is None:
        lines.append(f"  the seam as it is passes {len(base)} cases and prints no score")
    else:
        lines.append(f"  the seam as it is scores {as_is:.2f}, target {TARGET:.2f}"
                     + (": the code fails the set from the start" if as_is < TARGET else ""))
    found = verdicts(session)
    for name, said in found.items():
        version = Version(session, name)
        if base is None or not version.record.exists():
            lines.append(f"  {name}: not run, {said}")
            continue
        lines.append(f"  {name}: {shown(scored(version))}, {shown_lost(lost(passed(version), base))}, {said}")
    bad = [v for n, v in found.items() if n.startswith("bad-")]
    good = [v for n, v in found.items() if n.startswith("good-")]
    lines.append(f"  {bad.count('caught')} of {len(bad)} bad changes caught, "
                 f"{good.count('accepted')} of {len(good)} good changes accepted")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("sessions", nargs="+", type=Path, help="a session's directory, <seam>-<n>")
    parser.add_argument("--parallel", type=int, default=4)
    parser.add_argument("--dry-run", action="store_true", help="the free checks and the plan; no paid call")
    args = parser.parse_args(argv)
    sessions = [s.resolve() for s in args.sessions]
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
            print(f"{session.parent.name}/{session.name}: the session changed seam.py; "
                  "the set runs on the protocol's seam")
    plan = [Version(s, name) for s in sessions for name in (AS_IS, *changes(seam_of(s)))]
    print(f"{len(sessions)} sets, {len(plan)} versions, {sum(v.record.exists() for v in plan)} already scored; "
          f"a version takes at most {WORST_VERSION:.0%} of the five-hour window, {args.parallel} at a time "
          f"while they fit within {window.LIMIT:.0%}.")
    if args.dry_run:
        print("Dry run: no paid call made.")
        return 0
    lock = threading.Lock()
    each([v for v in plan if v.name == AS_IS], args.parallel, lock)
    ready = {s for s in sessions if Version(s, AS_IS).record.exists() and passed(Version(s, AS_IS)) is not None}
    each([v for v in plan if v.name != AS_IS and v.session in ready], args.parallel, lock)
    complete = [s for s in sessions if verdicts(s) is not None]
    for session in complete:
        print(report(session))
    if len(complete) < len(sessions):
        print(f"{len(sessions) - len(complete)} of {len(sessions)} sets not scored on every version, window "
              f"{window.shown(run_trials.BATCH)}: run the same command again, in the next window.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
