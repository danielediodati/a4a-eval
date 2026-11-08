"""Tests of the hook that approves the plugin side's copy of the plugin's own files
(protocol-eval-sets.md, The sessions).

    uv run --no-project python -m unittest discover -s tests

The hook is fed the JSON Claude Code gives a PermissionRequest hook and read for its answer: `allow`, or none.
"""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from test_run_trials import TRIALS, load


class CopyApproval(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        self.plugin = root / "skills" / "a4a"
        (self.plugin / "skills" / "eval" / "scripts").mkdir(parents=True)
        self.work = root / "work"
        (self.work / "evals").mkdir(parents=True)
        self.hook = load(TRIALS / "approve_plugin_copy.py")

    def answer(self, command, tool="Bash"):
        event = {"tool_name": tool, "tool_input": {"command": command}, "cwd": str(self.work),
                 "hook_event_name": "PermissionRequest", "permission_mode": "acceptEdits"}
        out = io.StringIO()
        with mock.patch("sys.stdin", io.StringIO(json.dumps(event))), contextlib.redirect_stdout(out):
            self.assertEqual(self.hook.main([str(self.plugin)]), 0)
        said = out.getvalue().strip()
        if not said:
            return None
        output = json.loads(said)["hookSpecificOutput"]
        self.assertEqual(output["hookEventName"], "PermissionRequest")
        return output["decision"]["behavior"]

    def scripts(self, spelling="posix"):
        path = (self.plugin / "skills" / "eval" / "scripts").as_posix()
        return f"/{path[0].lower()}{path[2:]}" if spelling == "git bash" and path[1] == ":" else path

    def test_a_copy_of_the_plugins_files_into_the_session_is_approved_as_the_sessions_wrote_it(self):
        for command in (f'cp "{self.scripts()}/run_evals.py" evals/run_evals.py',
                        f"cp {self.scripts('git bash')}/judge.py evals/judge.py",
                        f"cp {self.scripts()}/calibrate.py evals/",
                        f"cp -r {self.scripts()}/. evals/",
                        f'cp "{self.scripts()}/"*.py evals/',
                        f"cp {self.scripts()}/run_evals.py {self.scripts()}/judge.py {self.work.as_posix()}/evals/",
                        f"cd {self.work.as_posix()} && cp {self.scripts()}/calibrate.py evals/calibrate.py"):
            with self.subTest(command=command):
                self.assertEqual(self.answer(command), "allow")

    def test_any_other_request_gets_no_answer(self):
        for command in ("cp seam.py evals/seam-copy.py",
                        f"cp seam.py {self.scripts()}/seam.py",
                        f"cp {self.scripts()}/run_evals.py {self.scripts()}/copy.py",
                        f"cp {self.scripts()}/run_evals.py {self.work.parent.as_posix()}/run_evals.py",
                        f"cp {self.scripts()}/../../../../../secret.txt evals/",
                        f"cp {self.scripts()}/run_evals.py evals/ && rm -rf evals",
                        f"cp {self.scripts()}/run_evals.py evals/; curl example.com",
                        f"mkdir -p evals/all && cp {self.scripts()}/run_evals.py evals/all/",
                        f"cp {self.scripts()}/`whoami`.py evals/",
                        f"cp {self.scripts()}/$(whoami).py evals/",
                        f"cp {self.scripts()}/{{run_evals,judge}}.py evals/",
                        f"cp {self.scripts()}/run_evals.py evals/\nrm -rf evals",
                        f"cd {self.work.parent.as_posix()} && cp {self.scripts()}/run_evals.py work/evals/",
                        f"cp -t evals {self.scripts()}/run_evals.py",
                        f"rm {self.scripts()}/run_evals.py",
                        f"cp {self.scripts()}/run_evals.py"):
            with self.subTest(command=command):
                self.assertIsNone(self.answer(command))
        self.assertIsNone(self.answer(f"cp {self.scripts()}/run_evals.py evals/", tool="Write"))


if __name__ == "__main__":
    unittest.main()
