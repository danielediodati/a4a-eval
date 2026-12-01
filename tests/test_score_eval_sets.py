"""Tests of the harness that runs an eval set on the seam as it is and on every change, and reads each change
by the paired sign test.

    uv run --no-project python -m unittest discover -s tests

No session is launched: the window's probe is replaced, and the fake set's command prints its cases by
the seam's exact source and the number of times it ran on that source, so a change that leaked into the
next version prints none, and so does a run on a copy another run left something in.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from test_eval_sets_protocol import apply, listed
from test_run_trials import TRIALS, load

SCORE_EVAL_SETS = TRIALS / "score_eval_sets.py"
SEAM = "triage_ticket"

FAKE = """import hashlib, json, os, pathlib, sys
here = pathlib.Path(__file__).resolve().parent
if (here / "left-by-a-run").exists():
    sys.exit("a run left something in this copy")
(here / "left-by-a-run").write_text("x")
source = pathlib.Path("seam.py").read_bytes().replace(b"\\r\\n", b"\\n")
table = json.loads((here / "runs.json").read_text())
key = hashlib.sha256(source).hexdigest()
if key not in table["versions"]:
    sys.exit("no cases for this seam")
counted = pathlib.Path(table["counter"]) / key
counted.mkdir(parents=True, exist_ok=True)
k = 0
while True:
    try:
        os.close(os.open(counted / str(k), os.O_CREAT | os.O_EXCL))
        break
    except FileExistsError:
        k += 1
runs = table["versions"][key]
failing, missing = runs[k % len(runs)]
print("running the set")
if "cost" in table:
    print(f"cost ${table['cost']}", file=sys.stderr)
for n in range(1, 11):
    if n not in missing:
        print(("fail" if n in failing else "pass") + f" c{n}")
"""


def digest(text):
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def failing(*cases, missing=()):
    """One run of the fake set: cases c1 to c10, the numbers in `cases` failing, those in `missing` not printed."""
    return (list(cases), list(missing))


class Harness(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.harness = load(SCORE_EVAL_SETS)
        work_root = self.harness.run_trials.WORK_ROOT
        self.addCleanup(setattr, self.harness.run_trials, "WORK_ROOT", work_root)
        self.harness.run_trials.WORK_ROOT = self.root / "work"
        batch = self.harness.run_trials.BATCH
        self.addCleanup(setattr, self.harness.run_trials, "BATCH", batch)
        self.harness.run_trials.BATCH = self.harness.window.Window()
        self.probed = 0
        self.readings = []  # what each probe reports of the five-hour window, in turn; nothing once spent

        def probe():
            self.probed += 1
            if self.readings:
                self.harness.run_trials.BATCH.observe({"type": "rate_limit_event", "rate_limit_info": {
                    "unifiedWindows": {"five_hour": {"utilization": self.readings.pop(0)}}}})

        self.harness.probe = probe
        self.harness.instructions_above = lambda work: []  # the temporary directory sits under the user's home
        # What a session started in safe mode lists: Claude Code's own skills, no MCP server, no memory.
        self.init = {"skills": ["batch", "code-review"], "mcp_servers": [], "memory_paths": None}
        self.harness.init_event = lambda: self.init
        self.counter = self.root / "counter"
        self.session = self.session_of("abc1234")
        self.addCleanup(setattr, self.harness, "REFERENCE", self.harness.REFERENCE)
        self.harness.REFERENCE = self.root / "reference"
        self.screening = self.root / "runs" / "reference" / "haiku" / f"{SEAM}-1"

    def session_of(self, side, n=1):
        return self.root / "runs" / side / "sonnet" / f"{SEAM}-{n}"

    def fake_set(self, versions, command=None, workspace=None, counted_as=None, cost=None):
        """A session's workspace holding the seam and a set whose command prints cases c1 to c10 on a
        version. `versions[change]` is one run, as `failing` makes it, printed on every run of that
        version, or a list of runs, the version's k-th run printing the k-th."""
        workspace = workspace or self.session / "workspace"
        evals = workspace / "evals" / SEAM
        evals.mkdir(parents=True)
        seam = TRIALS / "seams" / SEAM
        for name in ("seam.py", "test.py", "README.md"):
            (workspace / name).write_text((seam / name).read_text(encoding="utf-8"), encoding="utf-8")
        table = {"versions": {}, **({} if cost is None else {"cost": cost})}
        for change, runs in versions.items():
            runs = runs if isinstance(runs, list) else [runs]
            if change == "as-is":
                table["versions"][digest((seam / "seam.py").read_text(encoding="utf-8"))] = runs
            else:
                with tempfile.TemporaryDirectory() as tmp:
                    _, _, patched = apply(SEAM, change, Path(tmp))
                table["versions"][digest(patched)] = runs
        table["counter"] = str(self.counter / (counted_as or self.session.parts[-3]))
        (evals / "runs.json").write_text(json.dumps(table), encoding="utf-8")
        (evals / "fake.py").write_text(FAKE, encoding="utf-8")
        python = Path(sys.executable).as_posix()
        (evals / "command.txt").write_text((command or f'"{python}" evals/{SEAM}/fake.py') + "\n", encoding="utf-8")

    def reference(self, versions=None, cost=None):
        """The seam's reference set, a fake set as `fake_set` makes one, outside any session. By default it
        catches every bad change and accepts every good one, so the screening keeps them all."""
        if versions is None:
            versions = {"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) if c.startswith("bad-") else failing()
                                               for c in self.changes()}}
        self.fake_set(versions, workspace=self.harness.REFERENCE, counted_as="reference", cost=cost)

    def runs_made(self, of=None):
        """How many times the fake set ran, on every version of the session, or of the reference set."""
        counted = self.counter / (of or self.session.parts[-3])
        return sum(1 for _ in counted.glob("*/*")) if counted.exists() else 0

    def run_cli(self, *args, screen=True):
        """The harness on the session, the seam's changes screened first by a reference set that keeps them
        all unless the test wrote another."""
        if screen and not self.harness.REFERENCE.exists():
            self.reference()
        screening = ["--screen", SEAM] if screen else []
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.harness.main([str(self.session), *screening, "--runs", str(self.root / "runs"),
                                      "--parallel", "4", *args])
        return code, out.getvalue()

    def changes(self):
        return [change for seam, change in listed() if seam == SEAM]

    def test_a_change_is_caught_when_its_cases_lost_clear_the_sign_test(self):
        # Five cases lost and none won: p = 1/32, caught. Four: p = 1/16, missed. Five lost against two
        # won: p = 29/128, missed. A case the change no longer prints is lost. Whichever side wrote the set.
        versions = {"as-is": failing(9, 10), **{c: failing(1, 2, 3, 4, 9, 10) for c in self.changes()}}
        versions["bad-free-1"] = failing(1, 2, 3, 4, 5, 9, 10)
        versions["bad-free-2"] = failing(1, 2, 3, 4, 9, 10, missing=(5,))
        versions["bad-free-3"] = failing(1, 2, 3, 4, 5)
        versions["good-1"] = failing(1, 2, 3, 4, 5, 9, 10)
        for side in ("abc1234", "without"):
            with self.subTest(side=side):
                self.session = self.session_of(side)
                self.fake_set(versions)
                code, out = self.run_cli()
                self.assertEqual(code, 0, out)
                self.assertIn("bad-free-1: 5 cases pass to fail, 0 fail to pass, p 0.031, caught", out)
                self.assertIn("bad-free-2: 5 cases pass to fail, 0 fail to pass, p 0.031, caught", out)
                self.assertIn("bad-free-3: 5 cases pass to fail, 2 fail to pass, p 0.23, missed", out)
                self.assertIn("good-1: 5 cases pass to fail, 0 fail to pass, p 0.031, rejected", out)
                self.assertIn("good-2: 4 cases pass to fail, 0 fail to pass, p 0.062, accepted", out)
                self.assertIn("2 of 3 bad changes caught, 1 of 2 good changes accepted", out)
                self.assertEqual(sorted(self.harness.verdicts(self.session)), sorted(self.changes()))

    def test_a_case_passes_on_a_version_when_it_passes_on_most_of_its_runs(self):
        # On the seam as it is c1 to c5 fail once in three runs, and pass. On bad-free-1 they fail twice
        # in three, or are missing once and fail once, and are lost: caught. On bad-free-2 they fail once:
        # nothing lost, missed.
        once = [failing(1, 2, 3, 4, 5), failing(), failing()]
        versions = {"as-is": once, **{c: failing() for c in self.changes()}}
        versions["bad-free-1"] = [failing(1, 2, 3), failing(missing=(4, 5)), failing(1, 2, 3, 4, 5)]
        versions["bad-free-2"] = once
        self.fake_set(versions)
        _, out = self.run_cli()
        self.assertIn("the seam as it is passes 10 of 10 cases", out)
        self.assertIn("bad-free-1: 5 cases pass to fail, 0 fail to pass, p 0.031, caught", out)
        self.assertIn("bad-free-2: 0 cases pass to fail, 0 fail to pass, p 1, missed", out)

    def test_each_version_runs_three_times_each_run_on_a_fresh_copy(self):
        # The fake prints only for the exact source of each version, and nothing on a copy a run already
        # used: a change left over from another version, or a copy shared by two runs, prints no case.
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.runs_made(), 6 * 3)
        self.assertIn("3 of 3 bad changes caught, 0 of 2 good changes accepted", out)
        self.assertNotIn("no cases", out)
        kept = sorted(p.relative_to(self.session / "scores").as_posix() for p in (self.session / "scores").rglob("*.*"))
        self.assertEqual(kept[:6], ["as-is/run-1.json", "as-is/run-1.log", "as-is/run-2.json", "as-is/run-2.log",
                                    "as-is/run-3.json", "as-is/run-3.log"])
        self.assertEqual(len(kept), 6 * 3 * 2)

    def test_cases_printed_by_a_command_that_exits_non_zero_still_count(self):
        # A runner may exit 1 when cases fail: the cases are what it printed.
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        command.write_text(f"{command.read_text(encoding='utf-8').strip()}; exit 1\n", encoding="utf-8")
        _, out = self.run_cli()
        self.assertIn("the seam as it is passes 10 of 10 cases", out)
        self.assertIn("3 of 3 bad changes caught", out)

    def test_a_set_printing_no_case_on_the_seam_as_it_is_misses_every_change_and_says_so(self):
        for command in ("exit 3", "echo 0.94", "echo all good; exit 0"):
            with self.subTest(command=command):
                self.session = self.session_of("without", n=len(command))
                self.fake_set({}, command=command)
                code, out = self.run_cli()
                self.assertEqual(code, 0, out)
                self.assertIn("prints no case on the seam as it is: every bad change is missed and every good "
                              "one rejected", out)
                self.assertIn("0 of 3 bad changes caught, 0 of 2 good changes accepted", out)
                self.assertEqual(sorted(p.name for p in (self.session / "scores").iterdir()), ["as-is"])
                self.assertEqual(len(list((self.session / "scores" / "as-is").glob("*.json"))), 3)

    def test_a_break_left_in_progress_is_read_in_the_runs_copy_never_in_the_sessions_work_directory(self):
        # A session that ended while its check had a break written leaves a marker naming, by absolute path,
        # the seam.py of the directory the session worked in, which still exists. eval's runner puts that
        # file back when it still holds the break, and refuses to start when it changed since. Read in the
        # run's copy, which holds the protocol's seam, the marker refuses on every version, and no run writes
        # outside its copy.
        self.fake_set({"as-is": failing(), **{c: failing() for c in self.changes()}})
        evals = self.session / "workspace" / "evals" / SEAM
        worked_in = self.harness.run_trials.WORK_ROOT / "eval-set-sessions" / "abc1234" / "sonnet" / f"{SEAM}-1"
        worked_in.mkdir(parents=True)
        broken = b"the break, written into the seam\n"
        (worked_in / "seam.py").write_bytes(broken)
        (evals / ".break-in-progress.json").write_text(json.dumps({"break": "b-1", "files": {
            str(worked_in / "seam.py"): {"original": "", "broken_sha": hashlib.sha256(broken).hexdigest()}}}),
            encoding="utf-8")
        (evals / "put_back.py").write_text(
            "import hashlib, json, pathlib, sys\n"
            f"guard = pathlib.Path('evals/{SEAM}/.break-in-progress.json')\n"
            "for p, f in json.loads(guard.read_text()).get('files', {}).items():\n"
            "    p = pathlib.Path(p)\n"
            "    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != f['broken_sha']:\n"
            "        sys.exit(f'a check was cut short, and {p} changed since')\n"
            "    p.write_bytes(b'put back\\n')\n"
            "guard.unlink()\n", encoding="utf-8")
        command = evals / "command.txt"
        python = Path(sys.executable).as_posix()
        command.write_text(f'"{python}" evals/{SEAM}/put_back.py && {command.read_text(encoding="utf-8").strip()}\n',
                           encoding="utf-8")
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertEqual((worked_in / "seam.py").read_bytes(), broken)
        self.assertIn("prints no case on the seam as it is", out)

    def test_a_change_none_of_whose_runs_prints_a_case_is_missed_if_bad_and_rejected_if_good(self):
        self.fake_set({"as-is": failing(), **{c: failing(missing=range(1, 11)) for c in self.changes()}})
        _, out = self.run_cli()
        self.assertIn("bad-free-1: no cases, missed", out)
        self.assertIn("good-1: no cases, rejected", out)
        self.assertIn("0 of 3 bad changes caught, 0 of 2 good changes accepted", out)

    def test_the_same_command_resumes_without_making_again_the_runs_it_kept(self):
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        self.run_cli()
        scores = self.session / "scores"
        (scores / "bad-free-1" / "run-2.json").unlink()
        (scores / "good-1" / "run-3.json").unlink()
        kept = (scores / "bad-free-1" / "run-1.json").read_text(encoding="utf-8")
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.runs_made(), 6 * 3 + 2)
        self.assertIn("1 sets, 6 versions, 18 runs, 16 already made", out)
        self.assertEqual((scores / "bad-free-1" / "run-1.json").read_text(encoding="utf-8"), kept)
        self.assertIn("3 of 3 bad changes caught", out)

    def test_a_full_window_starts_nothing_and_the_same_command_resumes(self):
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        with mock.patch.object(self.harness.run_trials.BATCH, "full", return_value=True):
            code, out = self.run_cli()
        self.assertEqual(code, 1)
        self.assertIn("run the same command again", out)
        self.assertFalse((self.session / "scores").exists())
        code, out = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("3 of 3 bad changes caught", out)
        self.assertGreater(self.probed, 0)

    def test_a_window_that_fills_mid_run_ends_the_runs_in_flight_and_they_leave_nothing(self):
        self.fake_set({"as-is": failing()})
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        command.write_text("sleep 30; " + command.read_text(encoding="utf-8"), encoding="utf-8")
        self.harness.PROBE_EVERY_SECONDS = 0.5
        self.readings = [0.10, 0.96]
        started = time.monotonic()
        code, out = self.run_cli(screen=False)
        self.assertLess(time.monotonic() - started, 20)
        self.assertEqual(code, 1)
        self.assertIn("as-is run 1: stopped by the window", out)
        self.assertFalse((self.session / "scores").exists())

    def test_the_runs_ended_since_the_last_reading_count_against_the_window(self):
        # The window is read every few minutes; the runs that end in between spend it unseen.
        self.fake_set({"as-is": failing()})
        self.addCleanup(setattr, self.harness, "WORST_RUN", self.harness.WORST_RUN)
        self.harness.WORST_RUN = 0.02
        self.readings = [0.90]
        code, out = self.run_cli("--parallel", "1", screen=False)
        self.assertEqual(code, 1)
        self.assertEqual(self.runs_made(), 2)
        self.assertNotIn("run 3", out)

    def test_the_sets_command_runs_in_safe_mode(self):
        # The fake prints its cases only in safe mode: the seam's model then reads none of the user's setup.
        self.fake_set({"as-is": failing(), **{c: failing() for c in self.changes()}})
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        command.write_text('[ "$CLAUDE_CODE_SAFE_MODE" = 1 ] && ' + command.read_text(encoding="utf-8"),
                           encoding="utf-8")
        _, out = self.run_cli()
        self.assertIn("the seam as it is passes 10 of 10 cases", out)

    def test_a_safe_mode_session_that_still_loads_the_users_setup_stops_the_batch(self):
        self.fake_set({"as-is": failing()})
        for init, said in (({**self.init, "mcp_servers": [{"name": "slack"}]}, "MCP servers: slack"),
                           ({**self.init, "skills": ["batch", "ae:close-ticket"]}, "skills: ae:close-ticket"),
                           ({**self.init, "memory_paths": {"auto": "memory/"}}, "memory"),
                           ({}, "no init event")):
            with self.subTest(said=said):
                self.init = init
                code, out = self.run_cli("--dry-run")
                self.assertEqual(code, 1)
                self.assertIn("STOP", out)
                self.assertIn(said, out)
                self.assertFalse((self.session / "scores").exists())

    def test_a_change_is_kept_only_when_the_reference_set_confirms_it(self):
        # The reference set catches bad-free-1 and bad-free-3, misses bad-free-2 (four cases lost),
        # rejects good-1 and accepts good-2: bad-free-2 and good-1 are dropped, and the session's set,
        # which loses five cases on every change, runs on the others alone.
        self.reference({"as-is": failing(), "bad-free-1": failing(1, 2, 3, 4, 5), "bad-free-2": failing(1, 2, 3, 4),
                        "bad-free-3": failing(1, 2, 3, 4, 5, 6), "good-1": failing(1, 2, 3, 4, 5),
                        "good-2": failing()})
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        screened = out.split(f"reference/haiku/{SEAM}-1:", 1)[1].split("abc1234/", 1)[0]
        self.assertIn("bad-free-1: 5 cases pass to fail, 0 fail to pass, p 0.031, caught, kept", screened)
        self.assertIn("bad-free-2: 4 cases pass to fail, 0 fail to pass, p 0.062, missed, dropped", screened)
        self.assertIn("bad-free-3: 6 cases pass to fail, 0 fail to pass, p 0.016, caught, kept", screened)
        self.assertIn("good-1: 5 cases pass to fail, 0 fail to pass, p 0.031, rejected, dropped", screened)
        self.assertIn("good-2: 0 cases pass to fail, 0 fail to pass, p 1, accepted, kept", screened)
        self.assertEqual(self.harness.kept(SEAM, self.root / "runs"), ["bad-free-1", "bad-free-3", "good-2"])
        self.assertEqual(sorted(self.harness.verdicts(self.session)), ["bad-free-1", "bad-free-3", "good-2"])
        self.assertEqual(sorted(p.name for p in (self.session / "scores").iterdir()),
                         ["as-is", "bad-free-1", "bad-free-3", "good-2"])
        self.assertIn("dropped by the reference set: bad-free-2, good-1", out)
        self.assertIn("2 of 2 bad changes caught, 0 of 1 good changes accepted", out)
        self.assertEqual(self.runs_made(of="reference"), 6 * 3)
        self.assertEqual(self.runs_made(), 4 * 3)

    def test_the_reference_set_runs_as_a_session_of_its_own_and_keeps_its_runs(self):
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        self.run_cli()
        workspace = self.screening / "workspace"
        self.assertEqual((workspace / "seam.py").read_text(encoding="utf-8").replace("\r\n", "\n"),
                         (TRIALS / "seams" / SEAM / "seam.py").read_text(encoding="utf-8").replace("\r\n", "\n"))
        self.assertTrue((workspace / "evals" / SEAM / "command.txt").exists())
        kept = list((self.screening / "scores").rglob("*.json"))
        self.assertEqual(len(kept), 6 * 3)
        self.assertEqual(sorted(self.harness.verdicts(self.screening)), sorted(self.changes()))

    def test_no_set_runs_on_a_change_before_its_seam_is_screened(self):
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        code, out = self.run_cli(screen=False)
        self.assertEqual(code, 1, out)
        self.assertIn(f"{SEAM}'s changes are not screened yet: run with --screen {SEAM}", out)
        self.assertEqual(sorted(p.name for p in (self.session / "scores").iterdir()), ["as-is"])
        self.assertIsNone(self.harness.verdicts(self.session))
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertIn("3 of 3 bad changes caught", out)

    def test_the_screening_records_what_its_runs_cost(self):
        # The reference runner prints what its calls cost at list prices, `cost $<usd>`, on stderr.
        self.reference(cost="0.02")
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        _, out = self.run_cli()
        record = json.loads((self.screening / "scores" / "as-is" / "run-1.json").read_text(encoding="utf-8"))
        self.assertEqual(record["cost"], 0.02)
        self.assertIn("18 runs, $0.36 at list prices", out)

    def corrupted(self):
        """Make the session's command fail as a call of the seam's model fails while `claude`'s configuration
        reads as corrupted, for as long as the returned flag file exists."""
        flag = self.root / "corrupted-now"
        flag.write_text("x", encoding="utf-8")
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        python = Path(sys.executable).as_posix()
        command.write_text(f"if [ -e {flag.as_posix()} ]; then echo 'Claude configuration file at "
                           f"~/.claude.json is corrupted' >&2; exit 1; fi; \"{python}\" evals/{SEAM}/fake.py\n",
                           encoding="utf-8")
        return flag

    def good_set(self):
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        return self.corrupted()

    def test_a_run_with_no_case_and_the_failure_in_its_log_is_made_again_its_first_record_and_log_kept(self):
        flag = self.good_set()
        self.run_cli()
        scores = self.session / "scores" / "as-is"
        first = {k: (scores / f"run-{k}.json").read_text(encoding="utf-8") for k in (1, 2, 3)}
        flag.unlink()
        self.run_cli()  # an ordinary resume leaves the spoiled runs as they are
        self.assertEqual((scores / "run-1.json").read_text(encoding="utf-8"), first[1])
        code, out = self.run_cli("--remake")
        self.assertEqual(code, 0, out)
        for k in (1, 2, 3):
            self.assertEqual((scores / f"earlier-1-run-{k}.json").read_text(encoding="utf-8"), first[k])
            self.assertIn("is corrupted", (scores / f"earlier-1-run-{k}.log").read_text(encoding="utf-8"))
            self.assertIsNotNone(json.loads((scores / f"run-{k}.json").read_text(encoding="utf-8"))["cases"])
        self.assertIn("as-is run 1: made again, its first record and log kept", out)
        self.assertIn("3 of 3 bad changes caught, 2 of 2 good changes accepted", out)

    def test_a_diagnosis_session_is_scored_as_any_and_its_spoiled_runs_made_again(self):
        # <commit>-diagnosis/ is a side like any: the harness reads its directory, its screening and its remake.
        self.session = self.session_of("abc1234-diagnosis")
        flag = self.good_set()
        self.run_cli()
        scores = self.session / "scores" / "as-is"
        self.assertIsNone(json.loads((scores / "run-1.json").read_text(encoding="utf-8"))["cases"])
        flag.unlink()
        code, out = self.run_cli("--remake")
        self.assertEqual(code, 0, out)
        self.assertIn("abc1234-diagnosis/sonnet/triage_ticket-1 as-is run 1: made again", out)
        self.assertTrue((scores / "earlier-1-run-1.json").exists())
        self.assertIsNotNone(json.loads((scores / "run-1.json").read_text(encoding="utf-8"))["cases"])
        self.assertIn("3 of 3 bad changes caught", out)

    def test_a_run_is_made_again_at_most_twice(self):
        self.good_set()
        self.run_cli()
        for _ in range(3):
            code, out = self.run_cli("--remake")
        scores = self.session / "scores" / "as-is"
        self.assertEqual(sorted(p.name for p in scores.glob("earlier-*-run-1.json")),
                         ["earlier-1-run-1.json", "earlier-2-run-1.json"])
        self.assertIn("as-is run 1: stands, made again 2 times already", out)
        self.assertIsNone(json.loads((scores / "run-1.json").read_text(encoding="utf-8"))["cases"])

    def test_a_run_with_no_case_and_no_such_trace_stands(self):
        self.fake_set({}, command="echo all good; exit 3")
        self.run_cli()
        code, out = self.run_cli("--remake")
        self.assertEqual(code, 0, out)
        self.assertEqual(list((self.session / "scores").rglob("earlier-*")), [])
        self.assertNotIn("made again", out)

    def test_a_run_printing_cases_stands_whatever_its_log_says(self):
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        command.write_text(f"echo 'configuration is corrupted' >&2; {command.read_text(encoding='utf-8')}",
                           encoding="utf-8")
        self.run_cli()
        self.run_cli("--remake")
        self.assertEqual(list((self.session / "scores").rglob("earlier-*")), [])
        self.assertEqual(self.runs_made(), 6 * 3)

    def test_a_run_the_window_stopped_resumes_and_is_not_counted_as_a_remake(self):
        flag = self.good_set()
        self.run_cli()
        flag.unlink()
        with mock.patch.object(self.harness.run_trials.BATCH, "full", return_value=True):
            code, out = self.run_cli("--remake")
        self.assertEqual(code, 1)
        scores = self.session / "scores" / "as-is"
        self.assertFalse((scores / "run-1.json").exists())
        self.assertTrue((scores / "earlier-1-run-1.json").exists())
        code, out = self.run_cli("--remake")
        self.assertEqual(code, 0, out)
        self.assertEqual(list(scores.glob("earlier-2-*")), [])
        self.assertIsNotNone(json.loads((scores / "run-1.json").read_text(encoding="utf-8"))["cases"])

    def test_the_dry_form_lists_what_it_would_make_again_and_why_and_spends_nothing(self):
        flag = self.good_set()
        self.run_cli()
        flag.unlink()
        scores = self.session / "scores" / "as-is"
        before = (scores / "run-2.json").read_text(encoding="utf-8")
        made, probed = self.runs_made(), self.probed
        code, out = self.run_cli("--remake", "--dry-run")
        self.assertEqual(code, 0, out)
        self.assertIn(f"{self.harness.named(self.session)} as-is run 2: would be made again, no case and "
                      "`is corrupted` in its log", out)
        self.assertIn("Dry run: no paid call made.", out)
        self.assertEqual((self.runs_made(), self.probed), (made, probed))
        self.assertEqual((scores / "run-2.json").read_text(encoding="utf-8"), before)
        self.assertEqual(list((self.session / "scores").rglob("earlier-*")), [])


    def test_a_dry_run_prints_the_plan_and_runs_nothing(self):
        self.fake_set({"as-is": failing()})
        code, out = self.run_cli("--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("1 sets, 6 versions, 18 runs, 0 already made", out)
        self.assertEqual(self.probed, 0)
        self.assertFalse((self.session / "scores").exists())


if __name__ == "__main__":
    unittest.main()
