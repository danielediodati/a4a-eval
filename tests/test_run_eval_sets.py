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
denied = [{"tool_name": "Bash", "tool_use_id": "t1", "tool_input": {"command": "cd x; find ."}}]     if os.environ.get("FAKE_DENIED") else []
print(json.dumps({"type": "result", "is_error": False, "result": "the set is written", "num_turns": 9,
                  "total_cost_usd": float(os.environ.get("FAKE_COST", "0.40")),
                  "permission_denials": denied}), flush=True)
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
    def test_a_plugin_a_session_wrote_into_stops_the_batch(self):
        self.addCleanup(setattr, self.runner, "plugin_dirty", self.runner.plugin_dirty)
        self.runner.plugin_dirty = lambda: " M a4a/skills/eval/scripts/run_evals.py"
        code, printed = self.main("abc1234", "--dry-run")
        self.assertEqual(code, 1, printed)
        self.assertIn("STOP: the submodule skills/ is not clean", printed)

    def test_only_the_plugin_side_may_calibrate_its_judge(self):
        def allowed(side):
            args = self.runner.session_args(side)
            return args[args.index("--allowedTools") + 1].split(" ")
        self.assertIn("Bash(EDD_JUDGE_MODEL=*", allowed("abc1234"))
        self.assertNotIn("Bash(EDD_JUDGE_MODEL=*", allowed("without"))
        self.assertIn("Bash(EVAL_SET=*", allowed("without"))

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
        # The same arguments up to the plugin, but for the judge's calibration the plugin side is allowed.
        allowed = drafted.index("--allowedTools") + 1
        drafted[allowed] = drafted[allowed].replace(f" {self.runner.JUDGE_CALIBRATION}", "")
        self.assertEqual(drafted[:drafted.index("--plugin-dir")], without[:len(drafted[:drafted.index("--plugin-dir")])])

    def test_only_the_plugin_side_gets_the_hook_that_approves_copying_the_plugins_files(self):
        self.batch("abc1234", "0.10", "0.40", "--at-most", "1")
        self.batch("without", "0.10", "0.40", "--at-most", "1")
        first = self.runner.plan()[0]
        drafted, without = self.seen("abc1234", first)["args"], self.seen("without", first)["args"]
        settings = json.loads(drafted[drafted.index("--settings") + 1])
        self.assertEqual(sorted(settings), ["autoMemoryEnabled", "hooks"])
        self.assertEqual(sorted(settings["hooks"]), ["PermissionRequest"])
        (hook,) = settings["hooks"]["PermissionRequest"]
        self.assertEqual(hook["matcher"], "Bash")
        (command,) = [h["command"] for h in hook["hooks"]]
        self.assertIn("approve_plugin_copy.py", command)
        self.assertTrue(command.endswith(f'"{self.runner.PLUGIN.as_posix()}"'), command)
        self.assertEqual(json.loads(without[without.index("--settings") + 1]), {"autoMemoryEnabled": False})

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


class BlockedSessions(Runner):
    """A session whose set prints no case on the seam as it is, after a command refused for want of
    someone to approve it, is made again with --remake, at most twice (protocol-eval-sets.md)."""

    def batch(self, *argv, denied=False):
        env = {"FAKE_USED": "0.10", "FAKE_COST": "0.40", "FAKE_DENIED": "1" if denied else ""}
        with mock.patch.dict(os.environ, env):
            return self.main("abc1234", "--parallel", "1", "--at-most", "1", *argv)

    def first(self):
        return self.runner.plan()[0].out(self.runs, "abc1234")

    def scored(self, cases):
        """The harness's three runs of the seam as it is, printing `cases` (None: no case)."""
        for k in (1, 2, 3):
            record = self.first() / "scores" / "as-is" / f"run-{k}.json"
            record.parent.mkdir(parents=True, exist_ok=True)
            record.write_text(json.dumps({"version": "as-is", "run": k, "cases": cases}), encoding="utf-8")

    def record(self):
        return json.loads((self.first() / "session.json").read_text(encoding="utf-8"))

    def attempts(self):
        where = self.runs / "abc1234" / "attempts" / "sonnet" / self.runner.plan()[0].name
        return sorted(p.name for p in where.iterdir()) if where.exists() else []

    def test_a_sessions_record_holds_the_denials_of_its_closing_result(self):
        self.batch(denied=True)
        self.assertEqual(self.record()["permission_denials"], [{"tool": "Bash", "command": "cd x; find ."}])
        self.batch()
        second = json.loads(self.runner.plan()[1].out(self.runs, "abc1234").joinpath("session.json").read_text(encoding="utf-8"))
        self.assertEqual(second["permission_denials"], [])

    def test_a_blocked_session_is_made_again_its_attempt_kept_and_at_most_twice(self):
        self.batch(denied=True)
        for remade in ("1", "2"):
            self.scored(None)
            code, printed = self.batch("--remake", denied=True)
            self.assertIn("made again", printed)
            self.assertEqual(self.attempts()[-1], remade)
            self.assertFalse((self.first() / "scores").exists())
        kept = self.runs / "abc1234" / "attempts" / "sonnet" / self.runner.plan()[0].name / "1"
        self.assertTrue((kept / "session.json").exists() and (kept / "scores" / "as-is" / "run-1.json").exists())
        self.scored(None)
        code, printed = self.batch("--remake", denied=True)
        self.assertEqual(self.attempts(), ["1", "2"])
        self.assertTrue((self.first() / "scores").exists())
        self.assertIn("made again 2 times already", printed)

    def test_a_session_with_no_denial_or_with_cases_printed_is_not_made_again(self):
        self.batch()
        self.scored(None)
        self.batch("--remake")
        self.assertEqual(self.attempts(), [])
        # A denial, but the set printed cases.
        record = self.first() / "session.json"
        record.write_text(json.dumps({**self.record(), "permission_denials": [{"tool": "Bash", "command": "x"}]}),
                          encoding="utf-8")
        self.scored({"case-1": True})
        self.batch("--remake")
        self.assertEqual(self.attempts(), [])


class ADiagnosis(Runner):
    """Named sessions of a commit's plugin side made again, apart from the round's (feature 13.8): into
    <commit>-diagnosis/, which the tally never reads, the round's sessions and attempts as they were."""

    NAMED = ("sonnet/triage_ticket-1", "haiku/extract_invoice-3")

    def round(self):
        with mock.patch.dict(os.environ, {"FAKE_USED": "0.10", "FAKE_COST": "0.40"}):
            self.main("abc1234", "--parallel", "1")
        attempt = self.runs / "abc1234" / "attempts" / "sonnet" / "triage_ticket-1" / "1"
        attempt.mkdir(parents=True)
        (attempt / "session.json").write_text("{}", encoding="utf-8")

    def tree(self, root):
        return {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}

    def diagnose(self, *argv):
        with mock.patch.dict(os.environ, {"FAKE_USED": "0.10", "FAKE_COST": "0.40"}):
            return self.main("abc1234", "--parallel", "1", "--diagnose", *self.NAMED, *argv)

    def test_a_named_session_is_made_again_apart_and_the_rounds_sessions_and_attempts_stay(self):
        self.round()
        before = self.tree(self.runs / "abc1234")
        code, printed = self.diagnose()
        self.assertEqual(code, 0, printed)
        self.assertEqual(self.tree(self.runs / "abc1234"), before)
        made = sorted(p.relative_to(self.runs / "abc1234-diagnosis").as_posix()
                      for p in (self.runs / "abc1234-diagnosis").glob("*/*"))
        self.assertEqual(made, ["haiku/extract_invoice-3", "sonnet/triage_ticket-1"])
        kept = self.runs / "abc1234-diagnosis" / "haiku" / "extract_invoice-3"
        for name in ("answer.md", "session.json", "workspace/seen.json"):
            self.assertTrue((kept / name).exists(), name)
        self.assertEqual(json.loads((kept / "session.json").read_text(encoding="utf-8"))["side"], "abc1234-diagnosis")
        self.assertIn("Every session made", printed)

    def test_a_diagnosis_session_loads_the_plugin_and_works_in_a_directory_of_its_own(self):
        self.round()
        self.diagnose()
        seen = json.loads((self.runs / "abc1234-diagnosis" / "sonnet" / "triage_ticket-1" / "workspace"
                           / "seen.json").read_text(encoding="utf-8"))
        self.assertEqual(seen["args"][seen["args"].index("--plugin-dir") + 1], str(self.runner.PLUGIN))
        self.assertIn("--settings", seen["args"])
        work = self.root / "work" / "eval-set-sessions"
        self.assertTrue((work / "abc1234" / "sonnet" / "triage_ticket-1" / "seen.json").exists())
        self.assertTrue((work / "abc1234-diagnosis" / "sonnet" / "triage_ticket-1" / "seen.json").exists())

    def test_a_diagnosis_made_is_not_made_again_and_its_cost_is_kept_apart(self):
        self.round()
        self.diagnose()
        code, printed = self.diagnose()
        self.assertEqual(code, 0, printed)
        self.assertIn("2 already made", printed)
        spent = (self.runs / "abc1234-diagnosis" / "spent.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(spent), 2)

    def test_the_dry_form_lists_what_it_would_make_and_makes_nothing(self):
        self.round()
        before = self.tree(self.runs)
        code, printed = self.diagnose("--dry-run")
        self.assertEqual(code, 0, printed)
        listed = [line.split()[0] for line in printed.splitlines() if line.startswith("  ")]
        self.assertEqual(sorted(listed), sorted(str(self.runs / "abc1234-diagnosis" / n) for n in
                                                ("sonnet/triage_ticket-1", "haiku/extract_invoice-3")))
        self.assertIn("to make", printed)
        self.assertIn("no paid call made", printed)
        self.assertEqual(self.tree(self.runs), before)

    def test_a_name_that_is_no_session_or_the_side_without_is_refused(self):
        for argv in (("abc1234", "--diagnose", "haiku/nothing-1"), ("without", "--diagnose", "haiku/extract_invoice-3")):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                self.main(*argv, "--dry-run")
        self.assertFalse(self.runs.exists())

    def test_copy_brings_the_round_session_with_its_scores_and_makes_no_session(self):
        self.round()
        scores = self.runs / "abc1234" / "haiku" / "extract_invoice-3" / "scores" / "as-is"
        scores.mkdir(parents=True)
        (scores / "run-1.json").write_text('{"cases": null}', encoding="utf-8")
        before = self.tree(self.runs / "abc1234")
        code, dry = self.main("abc1234", "--diagnose", "haiku/extract_invoice-3", "--copy", "--dry-run")
        self.assertIn("to copy", dry)
        self.assertFalse((self.runs / "abc1234-diagnosis").exists())
        code, printed = self.main("abc1234", "--diagnose", "haiku/extract_invoice-3", "--copy")
        self.assertEqual(code, 0, printed)
        copy = self.runs / "abc1234-diagnosis" / "haiku" / "extract_invoice-3"
        self.assertEqual(self.tree(copy), self.tree(self.runs / "abc1234" / "haiku" / "extract_invoice-3"))
        self.assertEqual(self.tree(self.runs / "abc1234"), before)
        self.assertFalse((self.runs / "abc1234-diagnosis" / "spent.jsonl").exists())  # no paid call


class SessionsThatLeftABreak(BlockedSessions):
    """A session whose set prints no case on the seam as it is, and which ended with a check's break
    left in progress beside the set (the marker `eval`'s runner writes), is made again too, at most
    twice; a session printing no case for another cause stands (protocol-eval-sets.md)."""

    MARKER = ".break-in-progress.json"

    def leave_break(self):
        marker = self.first() / "workspace" / "evals" / "triage_ticket" / self.MARKER
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.write_text("{}", encoding="utf-8")

    def test_a_session_with_the_marker_left_is_made_again_its_attempt_kept_and_at_most_twice(self):
        self.batch()
        for remade in ("1", "2"):
            self.leave_break()
            self.scored(None)
            code, printed = self.batch("--remake")
            self.assertIn("a check's break left in progress", printed)
            self.assertIn("made again", printed)
            self.assertEqual(self.attempts()[-1], remade)
            self.assertFalse((self.first() / "scores").exists())
        kept = self.runs / "abc1234" / "attempts" / "sonnet" / self.runner.plan()[0].name / "1"
        self.assertTrue((kept / "workspace" / "evals" / "triage_ticket" / self.MARKER).exists())
        self.leave_break()
        self.scored(None)
        code, printed = self.batch("--remake")
        self.assertEqual(self.attempts(), ["1", "2"])
        self.assertIn("made again 2 times already", printed)

    def test_the_dry_form_says_why_and_makes_nothing(self):
        self.batch()
        self.leave_break()
        self.scored(None)
        code, printed = self.batch("--remake", "--dry-run")
        self.assertIn("a check's break left in progress, would be made again", printed)
        self.assertEqual(self.attempts(), [])
        self.assertTrue((self.first() / "scores").exists())

    def test_a_refused_command_is_still_read_and_named(self):
        self.batch(denied=True)
        self.scored(None)
        code, printed = self.batch("--remake", "--dry-run", denied=True)
        self.assertIn("a command refused, would be made again", printed)

    def test_a_session_printing_no_case_for_another_cause_is_not_made_again(self):
        self.batch()
        self.scored(None)
        self.batch("--remake")
        self.assertEqual(self.attempts(), [])

    def test_a_marker_left_but_cases_printed_is_not_made_again(self):
        self.batch()
        self.leave_break()
        self.scored({"case-1": True})
        self.batch("--remake")
        self.assertEqual(self.attempts(), [])


if __name__ == "__main__":
    unittest.main()
