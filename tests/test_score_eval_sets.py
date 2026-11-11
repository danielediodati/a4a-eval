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

    def session_of(self, side, n=1):
        return self.root / "runs" / side / "sonnet" / f"{SEAM}-{n}"

    def fake_set(self, versions, command=None):
        """A session's workspace holding the seam and a set whose command prints cases c1 to c10 on a
        version. `versions[change]` is one run, as `failing` makes it, printed on every run of that
        version, or a list of runs, the version's k-th run printing the k-th."""
        workspace = self.session / "workspace"
        evals = workspace / "evals" / SEAM
        evals.mkdir(parents=True)
        seam = TRIALS / "seams" / SEAM
        for name in ("seam.py", "test.py", "README.md"):
            (workspace / name).write_text((seam / name).read_text(encoding="utf-8"), encoding="utf-8")
        table = {}
        for change, runs in versions.items():
            runs = runs if isinstance(runs, list) else [runs]
            if change == "as-is":
                table[digest((seam / "seam.py").read_text(encoding="utf-8"))] = runs
            else:
                with tempfile.TemporaryDirectory() as tmp:
                    _, _, patched = apply(SEAM, change, Path(tmp))
                table[digest(patched)] = runs
        counter = self.counter / self.session.parts[-3]
        (evals / "runs.json").write_text(json.dumps({"versions": table, "counter": str(counter)}), encoding="utf-8")
        (evals / "fake.py").write_text(FAKE, encoding="utf-8")
        python = Path(sys.executable).as_posix()
        (evals / "command.txt").write_text((command or f'"{python}" evals/{SEAM}/fake.py') + "\n", encoding="utf-8")

    def runs_made(self):
        """How many times the fake set ran, on every version of the session."""
        counted = self.counter / self.session.parts[-3]
        return sum(1 for _ in counted.glob("*/*")) if counted.exists() else 0

    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.harness.main([str(self.session), "--parallel", "4", *args])
        return code, out.getvalue()

    def changes(self):
        return [change for seam, change in listed() if seam == SEAM]

    def test_a_change_is_caught_when_its_cases_lost_clear_the_sign_test(self):
        # Five cases lost and none won: p = 1/32, caught. Four: p = 1/16, missed. Five lost against two
        # won: p = 29/128, missed. A case the change no longer prints is lost. Whichever side wrote the set.
        versions = {"as-is": failing(9, 10), **{c: failing(1, 2, 3, 4, 9, 10) for c in self.changes()}}
        versions["bad-free-1"] = failing(1, 2, 3, 4, 5, 9, 10)
        versions["bad-free-2"] = failing(1, 2, 3, 4, 9, 10, missing=(5,))
        versions["bad-constrained-1"] = failing(1, 2, 3, 4, 5)
        versions["good-1"] = failing(1, 2, 3, 4, 5, 9, 10)
        for side in ("abc1234", "without"):
            with self.subTest(side=side):
                self.session = self.session_of(side)
                self.fake_set(versions)
                code, out = self.run_cli()
                self.assertEqual(code, 0, out)
                self.assertIn("bad-free-1: 5 cases pass to fail, 0 fail to pass, p 0.031, caught", out)
                self.assertIn("bad-free-2: 5 cases pass to fail, 0 fail to pass, p 0.031, caught", out)
                self.assertIn("bad-constrained-2: 4 cases pass to fail, 0 fail to pass, p 0.062, missed", out)
                self.assertIn("bad-constrained-1: 5 cases pass to fail, 2 fail to pass, p 0.23, missed", out)
                self.assertIn("good-1: 5 cases pass to fail, 0 fail to pass, p 0.031, rejected", out)
                self.assertIn("good-2: 4 cases pass to fail, 0 fail to pass, p 0.062, accepted", out)
                self.assertIn("2 of 11 bad changes caught, 1 of 2 good changes accepted", out)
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
        self.assertEqual(self.runs_made(), 14 * 3)
        self.assertIn("11 of 11 bad changes caught, 0 of 2 good changes accepted", out)
        self.assertNotIn("no cases", out)
        kept = sorted(p.relative_to(self.session / "scores").as_posix() for p in (self.session / "scores").rglob("*.*"))
        self.assertEqual(kept[:6], ["as-is/run-1.json", "as-is/run-1.log", "as-is/run-2.json", "as-is/run-2.log",
                                    "as-is/run-3.json", "as-is/run-3.log"])
        self.assertEqual(len(kept), 14 * 3 * 2)

    def test_cases_printed_by_a_command_that_exits_non_zero_still_count(self):
        # A runner may exit 1 when cases fail: the cases are what it printed.
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        command.write_text(f"{command.read_text(encoding='utf-8').strip()}; exit 1\n", encoding="utf-8")
        _, out = self.run_cli()
        self.assertIn("the seam as it is passes 10 of 10 cases", out)
        self.assertIn("11 of 11 bad changes caught", out)

    def test_a_set_printing_no_case_on_the_seam_as_it_is_misses_every_change_and_says_so(self):
        for command in ("exit 3", "echo 0.94", "echo all good; exit 0"):
            with self.subTest(command=command):
                self.session = self.session_of("without", n=len(command))
                self.fake_set({}, command=command)
                code, out = self.run_cli()
                self.assertEqual(code, 0, out)
                self.assertIn("prints no case on the seam as it is: every bad change is missed and every good "
                              "one rejected", out)
                self.assertIn("0 of 11 bad changes caught, 0 of 2 good changes accepted", out)
                self.assertEqual(sorted(p.name for p in (self.session / "scores").iterdir()), ["as-is"])
                self.assertEqual(len(list((self.session / "scores" / "as-is").glob("*.json"))), 3)

    def test_a_change_none_of_whose_runs_prints_a_case_is_missed_if_bad_and_rejected_if_good(self):
        self.fake_set({"as-is": failing(), **{c: failing(missing=range(1, 11)) for c in self.changes()}})
        _, out = self.run_cli()
        self.assertIn("bad-free-1: no cases, missed", out)
        self.assertIn("good-1: no cases, rejected", out)
        self.assertIn("0 of 11 bad changes caught, 0 of 2 good changes accepted", out)

    def test_the_same_command_resumes_without_making_again_the_runs_it_kept(self):
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        self.run_cli()
        scores = self.session / "scores"
        (scores / "bad-free-1" / "run-2.json").unlink()
        (scores / "good-1" / "run-3.json").unlink()
        kept = (scores / "bad-free-1" / "run-1.json").read_text(encoding="utf-8")
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.runs_made(), 14 * 3 + 2)
        self.assertIn("1 sets, 14 versions, 42 runs, 40 already made", out)
        self.assertEqual((scores / "bad-free-1" / "run-1.json").read_text(encoding="utf-8"), kept)
        self.assertIn("11 of 11 bad changes caught", out)

    def test_a_full_window_starts_nothing_and_the_same_command_resumes(self):
        self.fake_set({"as-is": failing(), **{c: failing(1, 2, 3, 4, 5) for c in self.changes()}})
        with mock.patch.object(self.harness.run_trials.BATCH, "full", return_value=True):
            code, out = self.run_cli()
        self.assertEqual(code, 1)
        self.assertIn("run the same command again", out)
        self.assertFalse((self.session / "scores").exists())
        code, out = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("11 of 11 bad changes caught", out)
        self.assertGreater(self.probed, 0)

    def test_a_window_that_fills_mid_run_ends_the_runs_in_flight_and_they_leave_nothing(self):
        self.fake_set({"as-is": failing()})
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        command.write_text("sleep 30; " + command.read_text(encoding="utf-8"), encoding="utf-8")
        self.harness.PROBE_EVERY_SECONDS = 0.5
        self.readings = [0.10, 0.96]
        started = time.monotonic()
        code, out = self.run_cli()
        self.assertLess(time.monotonic() - started, 20)
        self.assertEqual(code, 1)
        self.assertIn("as-is run 1: stopped by the window", out)
        self.assertFalse((self.session / "scores").exists())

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

    def test_a_dry_run_prints_the_plan_and_runs_nothing(self):
        self.fake_set({"as-is": failing()})
        code, out = self.run_cli("--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("1 sets, 14 versions, 42 runs, 0 already made", out)
        self.assertEqual(self.probed, 0)
        self.assertFalse((self.session / "scores").exists())


if __name__ == "__main__":
    unittest.main()
