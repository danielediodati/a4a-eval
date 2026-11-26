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
                        f"cd {self.work.as_posix()} && cp {self.scripts()}/calibrate.py evals/calibrate.py",
                        f"mkdir -p evals/all && cp {self.scripts()}/run_evals.py evals/all/ && ls evals/all",
                        f"cp {self.scripts()}/run_evals.py evals/; cp {self.scripts()}/judge.py evals/"):
            with self.subTest(command=command):
                self.assertEqual(self.answer(command), "allow")

    def test_reads_of_the_plugin_and_the_session_are_approved_chained(self):
        for command in (f"ls -la {self.plugin.as_posix()}/skills/eval {self.scripts()}",
                        f'cat "{self.scripts()}/run_evals.py"',
                        f"head -20 {self.scripts()}/judge.py",
                        f"wc -l {self.scripts()}/*.py",
                        f"ls {self.scripts()} && cat {self.scripts()}/judge.py; wc -l {self.scripts()}/judge.py",
                        "ls",
                        "ls -la evals",
                        f"cd {self.work.as_posix()} && mkdir -p evals/a evals/b && ls evals"):
            with self.subTest(command=command):
                self.assertEqual(self.answer(command), "allow")

    def test_any_other_request_gets_no_answer(self):
        for command in (f"cat {self.work.parent.as_posix()}/secret.txt",
                        f"ls {self.work.parent.as_posix()}",
                        f"cat {self.scripts()}/../../../../../secret.txt",
                        f"cat {self.scripts()}/*/../../../../../*.txt",
                        f"cat {self.scripts()}/run_evals.py > evals/copy.py",
                        f"cat {self.scripts()}/run_evals.py | sh",
                        f"ls {self.scripts()} 2>/dev/null",
                        f"ls {self.scripts()} &",
                        f"ls {self.scripts()} || ls",
                        f"ls {self.scripts()} &&",
                        f"ls {self.scripts()} ;; ls",
                        f"ls $HOME; ls {self.scripts()}",
                        f"D={self.scripts()}; ls $D",
                        f"ls $(echo {self.scripts()})",
                        f"cat {self.scripts()}/run_evals.py\nwhoami",
                        f"cd {self.scripts()} && ls",
                        f"cd evals && cp {self.scripts()}/run_evals.py .",
                        f"mkdir evals/a",
                        f"mkdir -p {self.work.parent.as_posix()}/elsewhere",
                        f"mkdir -p evals/*",
                        f"mkdir -p evals && which python",
                        f"mkdir -p evals && cp {self.scripts()}/run_evals.py evals/ && python evals/run_evals.py",
                        f"cp {self.scripts()}/run_evals.py evals/ && claude --version",
                        f"cp {self.scripts()}/run_evals.py evals/* ",
                        f"head -n 5 {self.scripts()}/judge.py",
                        f"find {self.scripts()}",
                        f"sed -i s/a/b/ {self.scripts()}/judge.py",
                        f"echo hi && ls {self.scripts()}",
                        f"ls {self.scripts()} && rm evals/x",
                        f"cat {self.scripts()}/run_evals.py {self.work.parent.as_posix()}/x",
                        ''
                        ):
            with self.subTest(command=command):
                self.assertIsNone(self.answer(command))
        for command in ("cp seam.py evals/seam-copy.py",
                        f"cp seam.py {self.scripts()}/seam.py",
                        f"cp {self.scripts()}/run_evals.py {self.scripts()}/copy.py",
                        f"cp {self.scripts()}/run_evals.py {self.work.parent.as_posix()}/run_evals.py",
                        f"cp {self.scripts()}/../../../../../secret.txt evals/",
                        f"cp {self.scripts()}/run_evals.py evals/ && rm -rf evals",
                        f"cp {self.scripts()}/run_evals.py evals/; curl example.com",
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


PLUGIN = "C:/Users/dioda/source/personal/skills-eval/skills/a4a"
SESSIONS = "C:/a4a-trials/eval-set-sessions/bf6ad22"
# The commands the plugin side's sessions of bf6ad22 were refused (permission_denials of trials/runs-eval-sets/bf6ad22),
# as they wrote them: "PL" stands for the plugin's directory spelled C:/..., "PG" for it spelled /c/..., "SG" for
# the sessions' directory spelled /c/...; each with the session's directory it ran in.
ANSWERED = (
    ("haiku/action_items-2", 'mkdir -p SG/haiku/action_items-2/evals/action_items && cp "PG/skills/a4a/skills/eval/scripts/run_evals.py" '
                             "SG/haiku/action_items-2/evals/ && ls -la SG/haiku/action_items-2/evals"),
    ("haiku/triage_ticket-1", 'mkdir -p SG/haiku/triage_ticket-1/evals/triage_ticket && cp "PG/skills/a4a/skills/eval/scripts/run_evals.py" '
                              '"PG/skills/a4a/skills/eval/scripts/judge.py" "PG/skills/a4a/skills/eval/scripts/calibrate.py" '
                              "SG/haiku/triage_ticket-1/evals/"),
    ("haiku/recommend_products-1", "ls -la PG/skills/a4a/skills/eval PG/skills/a4a/skills/eval/scripts"),
    ("haiku/recommend_products-3", 'mkdir -p evals && cp "PL/skills/a4a/skills/eval/scripts/run_evals.py" '
                                   '"PL/skills/a4a/skills/eval/scripts/judge.py" "PL/skills/a4a/skills/eval/scripts/calibrate.py" evals/ && ls evals'),
    ("haiku/triage_ticket-2", 'ls -la "PL/skills/a4a/skills/eval/scripts"'),
    ("sonnet/extract_invoice-1", "mkdir -p evals && cp PG/skills/a4a/skills/eval/scripts/*.py evals/ && ls evals"),
    ("sonnet/extract_invoice-3", 'mkdir -p evals && cp "PL/skills/a4a/skills/eval/scripts/"*.py evals/ && ls evals'),
    ("sonnet/extract_invoice-3", 'mkdir -p evals && cp "PL/skills/a4a/skills/eval/scripts/run_evals.py" evals/run_evals.py'),
    ("sonnet/recommend_products-1", 'cp "PL/skills/a4a/skills/eval/scripts/run_evals.py" "PL/skills/a4a/skills/eval/scripts/judge.py" '
                                    '"PL/skills/a4a/skills/eval/scripts/calibrate.py" evals/ && ls evals'),
    ("sonnet/recommend_products-2", 'mkdir -p evals && cp "PG/skills/a4a/skills/eval/scripts/run_evals.py" '
                                    '"PG/skills/a4a/skills/eval/scripts/judge.py" "PG/skills/a4a/skills/eval/scripts/calibrate.py" evals/ && ls evals'),
    ("sonnet/recommend_products-2", "mkdir -p evals && cp PL/skills/a4a/skills/eval/scripts/run_evals.py PL/skills/a4a/skills/eval/scripts/judge.py "
                                    "PL/skills/a4a/skills/eval/scripts/calibrate.py evals/ && ls evals"),
    ("sonnet/triage_ticket-3", "cp PL/skills/a4a/skills/eval/scripts/*.py evals/ && ls evals"),
    ("sonnet/triage_ticket-3", 'cp "PL/skills/a4a/skills/eval/scripts/judge.py" evals/judge.py; '
                               'cp "PL/skills/a4a/skills/eval/scripts/calibrate.py" evals/calibrate.py; ls evals'),
)
# Refused as well and left so: each does something else beside, or reads from the plugin after a `cd` into it.
UNANSWERED = (
    ("haiku/action_items-1", 'ls -la SG/haiku/action_items-1 2>/dev/null; ls -la "PL/skills/a4a/skills/eval" 2>/dev/null'),  # redirection
    ("haiku/action_items-3", 'ls "PL/skills/a4a/skills/eval/" "PL/skills/a4a/skills/eval/scripts/" 2>&1'),  # redirection
    ("haiku/action_items-1", 'D="PL/skills/a4a/skills/eval"; ls -la "$D" "$D/scripts"; wc -l "$D"/*.md; which claude python'),  # variable
    ("haiku/action_items-1", 'cd "PL/skills/a4a/skills/eval" && ls -R && cat FORMAT.md && echo ---GRADERS--- && cat GRADERS.md'),  # cd into the plugin, echo
    ("haiku/triage_ticket-3", 'cd "SS/haiku/triage_ticket-3" && cp "PL/skills/a4a/skills/eval/scripts/run_evals.py" evals/ '
                              '&& ls evals && claude -p "Reply with the single word: ok" --model claude-haiku-5-5 | head -c 600'),  # claude, pipe
    ("sonnet/extract_invoice-3", 'cp "PL/skills/a4a/skills/eval/scripts/"*.py evals/ && ls evals; which python claude; python --version'),
    ("sonnet/action_items-2", 'cd SG/sonnet/action_items-2; find . -type f | grep -v node_modules | head -50; cat seam.py'),  # find, pipes
    ("sonnet/triage_ticket-3", 'cat README.md test.py | head -60; ls "PL/skills/a4a/skills/eval/scripts"; python --version'),  # pipe, python
)


class RealRefusals(unittest.TestCase):
    """The hook is fed the commands the eval sets' sessions were refused, from their records."""

    def setUp(self):
        self.hook = load(TRIALS / "approve_plugin_copy.py")

    def answers(self, session, command):
        sessions_g = "/c" + SESSIONS[2:]
        command = (command.replace("SG", sessions_g).replace("SS", SESSIONS)
                   .replace("PG", "/c" + PLUGIN[2:]).replace("PL", PLUGIN))
        cwd = f"{SESSIONS}/{session}"
        return self.hook.answers(command, cwd, PLUGIN)

    def test_every_refused_read_and_copy_of_the_plugins_scripts_is_approved(self):
        for session, command in ANSWERED:
            with self.subTest(command=command):
                self.assertTrue(self.answers(session, command))

    def test_the_refused_commands_that_do_something_else_stay_unanswered(self):
        for session, command in UNANSWERED:
            with self.subTest(command=command):
                self.assertFalse(self.answers(session, command))


if __name__ == "__main__":
    unittest.main()
