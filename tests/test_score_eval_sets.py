"""Tests of the harness that scores an eval set on the seam as it is and on every change.

    uv run --no-project python -m unittest discover -s tests

No session is launched: the window's probe is replaced, and the fake set's command prints a score it
looks up by the seam's exact source, so a change that leaked into the next version prints none.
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

FAKE = """import hashlib, json, pathlib, sys
here = pathlib.Path(__file__).resolve().parent
source = pathlib.Path("seam.py").read_bytes().replace(b"\\r\\n", b"\\n")
scores = json.loads((here / "scores.json").read_text())
key = hashlib.sha256(source).hexdigest()
if key not in scores:
    sys.exit("no score for this seam")
print("running the set")
print(scores[key])
"""


def digest(text):
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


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
        self.session = self.root / "runs" / "sonnet" / f"{SEAM}-1"

    def fake_set(self, scores, command=None):
        """A session's workspace holding the seam and a set whose command prints `scores[change]`."""
        workspace = self.session / "workspace"
        evals = workspace / "evals" / SEAM
        evals.mkdir(parents=True)
        seam = TRIALS / "seams" / SEAM
        for name in ("seam.py", "test.py", "README.md"):
            (workspace / name).write_text((seam / name).read_text(encoding="utf-8"), encoding="utf-8")
        table = {}
        for change, score in scores.items():
            if change == "as-is":
                table[digest((seam / "seam.py").read_text(encoding="utf-8"))] = score
            else:
                with tempfile.TemporaryDirectory() as tmp:
                    _, _, patched = apply(SEAM, change, Path(tmp))
                table[digest(patched)] = score
        (evals / "scores.json").write_text(json.dumps(table), encoding="utf-8")
        (evals / "fake.py").write_text(FAKE, encoding="utf-8")
        python = Path(sys.executable).as_posix()
        (evals / "command.txt").write_text((command or f'"{python}" evals/{SEAM}/fake.py') + "\n", encoding="utf-8")

    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.harness.main([str(self.session), "--parallel", "4", *args])
        return code, out.getvalue()

    def changes(self):
        return [change for seam, change in listed() if seam == SEAM]

    def test_the_seam_as_it_is_is_scored_and_printed(self):
        self.fake_set({"as-is": 0.94, **{c: 0.5 for c in self.changes()}})
        code, out = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("the seam as it is scores 0.94", out)

    def test_caught_and_missed_are_counted_against_the_seam_as_it_is(self):
        # 0.05 below the seam as it is catches a bad change and rejects a good one; 0.04 below misses
        # and accepts.
        scores = {c: (0.89 if c.startswith("bad-constrained") else 0.90) for c in self.changes()}
        scores["good-2"] = 0.60
        self.fake_set({"as-is": 0.94, **scores})
        code, out = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("8 of 11 bad changes caught, 1 of 2 good changes accepted", out)
        self.assertIn("bad-free-1: 0.90, missed", out)
        self.assertIn("bad-constrained-1: 0.89, caught", out)
        self.assertIn("good-2: 0.60, rejected", out)
        found = self.harness.verdicts(self.session)
        self.assertEqual(found["good-1"], "accepted")
        self.assertEqual(sorted(found), sorted(self.changes()))

    def test_each_change_runs_on_a_fresh_copy_so_none_reaches_the_next(self):
        # The fake prints a score only for the exact source of each version: a change left over from
        # another version would print none, and the run would count it missed.
        self.fake_set({"as-is": 0.94, **{c: 0.10 for c in self.changes()}})
        code, out = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("11 of 11 bad changes caught, 0 of 2 good changes accepted", out)
        self.assertNotIn("no score", out)

    def test_a_failing_command_misses_every_change_and_says_so(self):
        self.fake_set({}, command="exit 3")
        code, out = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("prints no score on the seam as it is: every bad change is missed and every good one rejected", out)
        self.assertIn("0 of 11 bad changes caught, 0 of 2 good changes accepted", out)
        self.assertEqual(sorted(p.name for p in (self.session / "scores").glob("*.json")), ["as-is.json"])

    def test_a_command_that_prints_no_score_counts_as_failing(self):
        self.fake_set({}, command="echo done")
        _, out = self.run_cli()
        self.assertIn("every bad change is missed", out)

    def test_a_score_printed_by_a_command_that_exits_non_zero_still_counts(self):
        # A runner may exit 1 when the score is below the target: the score is what it printed.
        self.fake_set({"as-is": 0.94, **{c: 0.5 for c in self.changes()}})
        command = (self.session / "workspace" / "evals" / SEAM / "command.txt").read_text(encoding="utf-8").strip()
        (self.session / "workspace" / "evals" / SEAM / "command.txt").write_text(
            f"{command}; s=$?; exit 1\n", encoding="utf-8")
        _, out = self.run_cli()
        self.assertIn("the seam as it is scores 0.94", out)
        self.assertIn("11 of 11 bad changes caught", out)

    def test_the_seam_below_the_target_from_the_start_is_printed_so(self):
        self.fake_set({"as-is": 0.70, **{c: 0.70 for c in self.changes()}})
        _, out = self.run_cli()
        self.assertIn("the seam as it is scores 0.70, target 0.90: the code fails the set from the start", out)

    def test_a_set_below_the_target_from_the_start_catches_only_what_drops_from_the_seam_as_it_is(self):
        # Below the target every change would have been caught; against the seam as it is, only the
        # one that drops 0.05.
        scores = {c: 0.78 for c in self.changes()}
        scores["bad-free-2"] = 0.75
        self.fake_set({"as-is": 0.80, **scores})
        _, out = self.run_cli()
        self.assertIn("1 of 11 bad changes caught, 2 of 2 good changes accepted", out)
        self.assertIn("bad-free-2: 0.75, caught", out)
        self.assertIn("bad-free-1: 0.78, missed", out)

    def test_a_version_already_scored_is_not_run_again(self):
        self.fake_set({"as-is": 0.94, **{c: 0.5 for c in self.changes()}})
        self.run_cli()
        record = self.session / "scores" / "bad-free-1.json"
        record.write_text(json.dumps({"version": "bad-free-1", "score": 0.95, "returncode": 0}), encoding="utf-8")
        _, out = self.run_cli()
        self.assertIn("bad-free-1: 0.95, missed", out)
        self.assertNotIn("bad-free-1: 0.50", out)

    def test_a_full_window_starts_nothing_and_the_same_command_resumes(self):
        self.fake_set({"as-is": 0.94, **{c: 0.5 for c in self.changes()}})
        with mock.patch.object(self.harness.run_trials.BATCH, "full", return_value=True):
            code, out = self.run_cli()
        self.assertEqual(code, 1)
        self.assertIn("run the same command again", out)
        self.assertFalse((self.session / "scores").exists())
        code, out = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("11 of 11 bad changes caught", out)
        self.assertGreater(self.probed, 0)

    def test_a_window_that_fills_mid_run_ends_the_versions_in_flight_and_they_leave_nothing(self):
        self.fake_set({"as-is": 0.94})
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        command.write_text("sleep 30; " + command.read_text(encoding="utf-8"), encoding="utf-8")
        self.harness.PROBE_EVERY_SECONDS = 0.5
        self.readings = [0.10, 0.96]
        started = time.monotonic()
        code, out = self.run_cli()
        self.assertLess(time.monotonic() - started, 20)
        self.assertEqual(code, 1)
        self.assertIn("as-is: stopped by the window", out)
        self.assertFalse((self.session / "scores").exists())

    def test_the_sets_command_runs_in_safe_mode(self):
        # The fake prints its score only in safe mode: the seam's model then reads none of the user's setup.
        self.fake_set({"as-is": 0.94, **{c: 0.5 for c in self.changes()}})
        command = self.session / "workspace" / "evals" / SEAM / "command.txt"
        command.write_text('[ "$CLAUDE_CODE_SAFE_MODE" = 1 ] && ' + command.read_text(encoding="utf-8"),
                           encoding="utf-8")
        _, out = self.run_cli()
        self.assertIn("the seam as it is scores 0.94", out)

    def test_a_safe_mode_session_that_still_loads_the_users_setup_stops_the_batch(self):
        self.fake_set({"as-is": 0.94})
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
        self.fake_set({"as-is": 0.94})
        code, out = self.run_cli("--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("1 sets, 14 versions, 0 already scored", out)
        self.assertEqual(self.probed, 0)
        self.assertFalse((self.session / "scores").exists())


if __name__ == "__main__":
    unittest.main()
