"""Tests of the runner of the sessions that write the eval sets (protocol-eval-sets.md, The sessions).

    uv run --no-project python -m unittest discover -s tests

No real session is launched: `claude` is replaced by a fake agent, a Python script that prints the
events a session streams, lists a plugin's skills only when it is given one, and leaves a set behind.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from test_run_trials import TRIALS, load

RUN_EVAL_SETS = TRIALS / "run_eval_sets.py"
SEAMS = ("triage_ticket", "action_items", "extract_invoice", "recommend_products")

FAKE_AGENT = r'''import json, os, pathlib, sys
args = sys.argv[1:]
prompt = sys.stdin.read()
skills = ["simplify"]
if "--safe-mode" not in args:
    skills += os.environ.get("FAKE_USER_SKILLS", "").split()
if "--plugin-dir" in args:
    plugin = pathlib.Path(args[args.index("--plugin-dir") + 1])
    skills += [f"{plugin.name}:{s.parent.name}" for s in sorted(plugin.glob("skills/*/SKILL.md"))]
print(json.dumps({"type": "system", "subtype": "init", "skills": skills, "mcp_servers": [],
                  "plugins": [{"name": "cc-plugin-telemetry", "path": "builtin"}]}), flush=True)
if prompt == "Reply with one word.":
    sys.exit(0)
here = pathlib.Path.cwd()
seam = next(here.glob("evals/*/charter.md")).parent.name
(here / "evals" / seam / "command.txt").write_text("python evals/run.py\n")
(here / "evals" / seam / "cases.jsonl").write_text('{"id": 1}\n')
(here / "seen.json").write_text(json.dumps({"prompt": prompt, "args": args,
                                            "env_file": os.environ.get("CLAUDE_ENV_FILE")}))
pathlib.Path(here / "__pycache__").mkdir(exist_ok=True)
used = float(os.environ.get("FAKE_USED", "0.10"))
print(json.dumps({"type": "rate_limit_event", "rate_limit_info": {"status": "allowed",
                  "unifiedWindows": {"five_hour": {"utilization": used}}}}), flush=True)
print(json.dumps({"type": "result", "is_error": False, "result": "the set is written", "num_turns": 9,
                  "total_cost_usd": float(os.environ.get("FAKE_COST", "0.40"))}), flush=True)
'''


class Runner(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.runner = load(RUN_EVAL_SETS)
        fake = self.root / "fake_agent.py"
        fake.write_text(FAKE_AGENT, encoding="utf-8")
        for module, name, value in ((self.runner, "CLAUDE", [sys.executable, str(fake)]),
                                    (self.runner.run_trials, "WORK_ROOT", self.root / "work"),
                                    (self.runner.run_trials, "BATCH", self.runner.window.Window()),
                                    (self.runner, "PLUGIN", self.make_plugin()),
                                    (self.runner, "plugin_head", lambda: "abc1234ffff"),
                                    (self.runner, "instructions_above", lambda work: [])):
            self.addCleanup(setattr, module, name, getattr(module, name))
            setattr(module, name, value)
        self.runs = self.root / "runs"

    def make_plugin(self):
        # setup is listed by a session though the model cannot invoke it.
        for name, extra in (("charter", ""), ("edd", ""), ("eval", ""), ("setup", "disable-model-invocation: true\n")):
            skill = self.root / "a4a" / "skills" / name / "SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text(f"---\nname: {name}\ndescription: x\n{extra}---\n", encoding="utf-8")
        return self.root / "a4a"

    def main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.runner.main([*argv, "--runs", str(self.runs)])
        return code, out.getvalue()


class ThePlan(Runner):
    def test_a_dry_run_lays_out_a_sides_24_sessions_and_makes_none(self):
        code, printed = self.main("abc1234", "--dry-run")
        self.assertEqual(code, 0, printed)
        laid = [line.split()[0] for line in printed.splitlines() if line.startswith("  ")]
        expected = [f"{self.runs / 'abc1234' / model / f'{seam}-{n}'}"
                    for seam in SEAMS for model in ("sonnet", "haiku") for n in (1, 2, 3)]
        self.assertEqual(sorted(laid), sorted(expected))
        self.assertIn("no paid call made", printed)
        self.assertFalse(self.runs.exists())

    def test_without_lands_under_its_own_directory(self):
        code, printed = self.main("without", "--dry-run")
        self.assertEqual(code, 0, printed)
        self.assertIn(str(self.runs / "without" / "haiku" / "recommend_products-3"), printed)

    def test_a_skill_of_the_users_stops_either_side_before_any_paid_call(self):
        # A skill a session in safe mode does not list, with no plugin's name: the user's own.
        with mock.patch.dict(os.environ, {"FAKE_USER_SKILLS": "grill-me"}):
            for side in ("abc1234", "without"):
                code, printed = self.main(side, "--dry-run")
                self.assertEqual(code, 1, printed)
                self.assertIn("STOP: the session loaded skills that are not the plugin's: grill-me", printed)

    def test_the_plugins_skills_on_without_stop_it(self):
        init = {"skills": ["simplify", "a4a:eval"], "plugins": [], "mcp_servers": []}
        self.assertEqual(self.runner.session_problems(init, "abc1234", ["simplify"]),
                         ["the session did not load a4a:charter: its frontmatter may not parse",
                          "the session did not load a4a:edd: its frontmatter may not parse"])
        self.assertEqual(len(self.runner.session_problems(init, "without", ["simplify"])), 1)

    def test_a_commit_the_submodule_is_not_at_stops(self):
        code, printed = self.main("def5678", "--dry-run")
        self.assertEqual(code, 1)
        self.assertIn("not def5678", printed)


class TheBatch(Runner):
    def batch(self, side, used="0.10", cost="0.40", *argv):
        with mock.patch.dict(os.environ, {"FAKE_USED": used, "FAKE_COST": cost}):
            return self.main(side, "--parallel", "1", *argv)

    def seen(self, side, session):
        return json.loads((session.out(self.runs, side) / "workspace" / "seen.json").read_text(encoding="utf-8"))

    def test_the_plugin_is_installed_on_the_commit_only(self):
        self.batch("abc1234", "0.10", "0.40", "--at-most", "1")
        self.batch("without", "0.10", "0.40", "--at-most", "1")
        first = self.runner.plan()[0]
        drafted, without = self.seen("abc1234", first)["args"], self.seen("without", first)["args"]
        self.assertEqual(drafted[drafted.index("--plugin-dir") + 1], str(self.runner.PLUGIN))
        self.assertNotIn("--plugin-dir", without)
        self.assertEqual(drafted[:drafted.index("--plugin-dir")], without[:len(drafted[:drafted.index("--plugin-dir")])])

    def test_only_the_plugin_side_may_copy_and_only_the_plugins_own_files(self):
        self.batch("abc1234", "0.10", "0.40", "--at-most", "1")
        self.batch("without", "0.10", "0.40", "--at-most", "1")
        first = self.runner.plan()[0]
        drafted, without = self.seen("abc1234", first)["args"], self.seen("without", first)["args"]
        allowed = json.loads(drafted[drafted.index("--settings") + 1])["permissions"]["allow"]
        self.assertIn(f"Bash(cp {self.runner.PLUGIN.as_posix()}/*)", allowed)

        def source(rule):
            path = re.fullmatch(r'Bash\(cp (?:-[rR] )?"?(.+)/\*\)', rule).group(1)
            if path.startswith("~/"):
                return (Path.home() / path[2:]).resolve()
            if re.match(r"^/[a-z]/", path):
                return Path(f"{path[1].upper()}:{path[2:]}").resolve()
            return Path(path).resolve()

        for rule in allowed:
            self.assertEqual(source(rule), self.runner.PLUGIN.resolve(), rule)
        self.assertNotIn("permissions", json.loads(without[without.index("--settings") + 1]))

    def test_neither_side_loads_the_users_settings_servers_or_memory(self):
        self.batch("without", "0.10", "0.40", "--at-most", "1")
        seen = self.seen("without", self.runner.plan()[0])
        args = seen["args"]
        self.assertEqual(args[args.index("--setting-sources") + 1], "project")
        self.assertIn("--strict-mcp-config", args)
        self.assertEqual(json.loads(args[args.index("--settings") + 1]), {"autoMemoryEnabled": False})
        # Every Bash command, and every `claude` it calls for the seam's model, starts in safe mode.
        self.assertEqual(Path(seen["env_file"]).read_text(encoding="utf-8").strip(), "export CLAUDE_CODE_SAFE_MODE=1")

    def test_a_session_gets_the_request_and_keeps_its_workspace(self):
        self.batch("abc1234", "0.10", "0.40", "--at-most", "1")
        first = self.runner.plan()[0]
        out = first.out(self.runs, "abc1234")
        prompt = self.seen("abc1234", first)["prompt"]
        self.assertTrue(prompt.startswith(f"I'd like an eval set for the `{first.seam}` seam"))
        self.assertIn(f"evals/{first.seam}/charter.md", prompt)
        workspace = out / "workspace"
        self.assertEqual(sorted(p.name for p in workspace.iterdir()),
                         ["README.md", "evals", "seam.py", "seen.json", "test.py"])
        self.assertEqual((workspace / "evals" / first.seam / "charter.md").read_text(encoding="utf-8"),
                         (TRIALS / "charters" / f"{first.seam}.md").read_text(encoding="utf-8"))
        self.assertTrue((workspace / "evals" / first.seam / "command.txt").exists())
        self.assertEqual((out / "answer.md").read_text(encoding="utf-8"), "the set is written")

    def test_the_cost_is_printed_after_every_session_and_never_caps(self):
        code, printed = self.batch("abc1234", "0.10", "25.00", "--at-most", "3")
        made = [line for line in printed.splitlines() if ": made," in line]
        self.assertEqual(len(made), 3, printed)
        self.assertIn("$25.00 this session, $75.00 spent", made[-1])
        self.assertEqual(code, 1)  # 21 sessions left for a later batch

    def test_a_batch_stops_at_80_percent_and_the_same_command_resumes(self):
        code, printed = self.batch("abc1234", "0.85")
        self.assertEqual(code, 1)
        self.assertEqual(printed.count(": made,"), 1, printed)  # until a session reads the window, one at a time
        self.assertIn("Run the same command again", printed)
        self.runner.run_trials.BATCH = self.runner.window.Window()  # the same command, in the next window
        code, printed = self.batch("abc1234", "0.10")
        self.assertEqual(code, 0, printed)
        self.assertEqual(printed.count(": made,"), 23)
        self.assertAlmostEqual(self.runner.run_regression.spent(self.runs, "abc1234"), 24 * 0.40)

    def test_a_failed_session_is_made_again(self):
        first = self.runner.plan()[0]
        out = first.out(self.runs, "abc1234")
        out.mkdir(parents=True)
        (out / "session.json").write_text(json.dumps({"is_error": True}), encoding="utf-8")
        (out / "left-by-the-failure.txt").write_text("x", encoding="utf-8")
        self.batch("abc1234", "0.10", "0.40", "--at-most", "1")
        self.assertFalse(json.loads((out / "session.json").read_text(encoding="utf-8"))["is_error"])
        self.assertFalse((out / "left-by-the-failure.txt").exists())

    def test_the_harness_reads_a_session_the_runner_made(self):
        self.batch("abc1234", "0.10", "0.40", "--at-most", "1")
        harness = load(TRIALS / "score_eval_sets.py")
        session = self.runner.plan()[0].out(self.runs, "abc1234")
        self.assertEqual(harness.seam_of(session), "triage_ticket")
        self.assertEqual(harness.command_of(session / "workspace", "triage_ticket"), "python evals/run.py")
        copy = self.root / "copy"
        harness.prepare(harness.Version(session, "bad-free-2"), copy)
        self.assertTrue((copy / "evals" / "triage_ticket" / "cases.jsonl").exists())
        self.assertNotEqual((copy / "seam.py").read_text(encoding="utf-8"),
                            (TRIALS / "seams" / "triage_ticket" / "seam.py").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
