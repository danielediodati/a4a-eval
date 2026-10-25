"""Tests of the regression set's command: what it runs, how it reads the set, when it stops.

    uv run --no-project python -m unittest discover -s tests

No session is launched: a test that reaches a real `claude` fails (test_run_trials.py).
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from test_run_trials import TRIALS, load

RUN_REGRESSION = TRIALS / "run_regression.py"


class ThePlan(unittest.TestCase):
    def setUp(self):
        self.reg = load(RUN_REGRESSION)

    def test_the_core_is_thirteen_first_runs(self):
        core = self.reg.plan_core()
        self.assertEqual(len(core), 13)
        self.assertEqual(sorted(r.trial for r in core if r.model != "sonnet"), ["D3-1", "D4-1", "E1-1", "E5-1"])
        self.assertEqual({r.model for r in core if r.trial == "E5-1"}, {"opus-5"})
        self.assertIn(("sonnet", "recommend_products-08-1"), {(r.model, r.trial) for r in core})

    def test_the_extended_set_is_129_runs_the_core_among_them(self):
        extended = self.reg.plan_extended()
        self.assertEqual(len(extended), 129)
        self.assertEqual(len({(r.model, r.trial) for r in extended}), 129)
        self.assertLessEqual({(r.model, r.trial) for r in self.reg.plan_core()},
                             {(r.model, r.trial) for r in extended})
        self.assertEqual(sum(r.model == "haiku" for r in extended), 54)
        self.assertEqual(sum(r.model in ("opus", "opus-5") for r in extended), 21)

    def test_a_run_lands_under_the_plugin_commit(self):
        run = self.reg.plan_core()[0]
        self.assertEqual(run.out(Path("R"), "abc1234"), Path("R") / "abc1234" / run.model / run.trial)


def verdict(reference):
    return ("## Lines\n\n| line | verdict | reason |\n| --- | --- | --- |\n| F1 | held | ok |\n\n"
            f"## Reference\n\n- reference: {reference}\n- why: x\n")


class JudgedRuns(unittest.TestCase):
    """Runs of the set in a temporary runs folder, each with the verdict a test gives it."""

    def setUp(self):
        self.reg = load(RUN_REGRESSION)
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.runs = Path(self._tmp.name)

    def judge(self, runs, outcomes, commit="abc1234"):
        for run, outcome in zip(runs, outcomes):
            out = run.out(self.runs, commit)
            out.mkdir(parents=True, exist_ok=True)
            (out / "verdict.md").write_text(verdict(outcome), encoding="utf-8")

    def by_group(self, runs, holding):
        """Outcomes giving each group as many holds as `holding` says, the rest misses."""
        left, outcomes = dict(holding), []
        for run in runs:
            group = self.reg.group(run)
            outcomes.append("holds" if left[group] > 0 else "misses")
            left[group] -= 1
        return outcomes


class Readings(JudgedRuns):
    """The bars of protocol-regression.md."""

    def test_the_core_passes_at_eleven_of_thirteen(self):
        self.judge(self.reg.plan_core(), ["holds"] * 11 + ["misses"] * 2)
        self.assertEqual(self.reg.read_core(self.runs, "abc1234", {}).verdict, "passes")

    def test_the_core_fails_at_ten_of_thirteen(self):
        self.judge(self.reg.plan_core(), ["holds"] * 10 + ["misses"] * 3)
        self.assertEqual(self.reg.read_core(self.runs, "abc1234", {}).verdict, "fails")

    def test_a_core_with_a_run_not_judged_is_not_read(self):
        self.judge(self.reg.plan_core()[:12], ["holds"] * 12)
        self.assertEqual(self.reg.read_core(self.runs, "abc1234", {}).verdict, "incomplete")

    def test_a_correction_replaces_the_judges_verdict(self):
        core = self.reg.plan_core()
        self.judge(core, ["holds"] * 10 + ["misses"] * 3)
        corrected = {f"abc1234/{core[-1].model}/{core[-1].trial}": "holds"}
        self.assertEqual(self.reg.read_core(self.runs, "abc1234", corrected).verdict, "passes")

    def test_the_extended_set_holds_at_85_percent_on_each_group(self):
        runs = self.reg.plan_extended()
        self.judge(runs, self.by_group(runs, {"sonnet": 46, "haiku": 46, "reps": 18}))
        reading = self.reg.read_extended(self.runs, "abc1234", {})
        self.assertEqual(reading.verdict, "holds")
        self.assertEqual(reading.groups, {"sonnet": (46, 54), "haiku": (46, 54), "reps": (18, 21)})

    def test_one_group_below_its_bar_and_the_set_does_not_hold(self):
        runs = self.reg.plan_extended()
        self.judge(runs, self.by_group(runs, {"sonnet": 54, "haiku": 45, "reps": 21}))
        self.assertEqual(self.reg.read_extended(self.runs, "abc1234", {}).verdict, "does not hold")

    def test_corrections_are_read_from_the_calibration_file(self):
        path = self.runs / "calibration.md"
        path.write_text("| # | run | judge | user |\n| --- | --- | --- | --- |\n"
                        "| A | `abc1234/sonnet/E1-1` | misses | holds |\n"
                        "| B | `abc1234/haiku/action_items-04-2` | holds | agrees |\n", encoding="utf-8")
        self.assertEqual(self.reg.corrections(path), {"abc1234/sonnet/E1-1": "holds"})
        self.assertEqual(self.reg.corrections(self.runs / "none.md"), {})


class ChangedVerdicts(JudgedRuns):
    """Every run of the set after the first shows the user the verdicts whose outcome changed."""

    def started(self, commit, when):
        (self.runs / commit).mkdir(parents=True, exist_ok=True)
        (self.runs / commit / "run.json").write_text(json.dumps({"started": when}), encoding="utf-8")

    def test_the_outcomes_that_changed_since_the_last_run(self):
        core = self.reg.plan_core()
        self.judge(core, ["holds"] * 13, commit="old0001")
        self.judge(core, ["misses"] + ["holds"] * 12, commit="new0002")
        self.started("old0001", "2026-10-20T20:00:00")
        self.started("new0002", "2026-10-26T20:00:00")
        changed = self.reg.changed(self.runs, "new0002", {})
        self.assertEqual(changed, [(f"{core[0].model}/{core[0].trial}", "holds", "misses", "x")])

    def test_the_last_run_is_the_latest_before_this_one(self):
        core = self.reg.plan_core()
        self.judge(core, ["misses"] * 13, commit="older01")
        self.judge(core, ["holds"] * 13, commit="old0001")
        self.judge(core, ["holds"] * 13, commit="new0002")
        self.started("older01", "2026-10-01T20:00:00")
        self.started("old0001", "2026-10-20T20:00:00")
        self.started("new0002", "2026-10-26T20:00:00")
        self.assertEqual(self.reg.changed(self.runs, "new0002", {}), [])

    def test_the_first_run_of_the_set_has_nothing_to_compare(self):
        self.judge(self.reg.plan_core(), ["holds"] * 13, commit="new0002")
        self.started("new0002", "2026-10-26T20:00:00")
        self.assertIsNone(self.reg.changed(self.runs, "new0002", {}))


class Caps(JudgedRuns):
    """A cap reached stops the set where it is: no run or verdict starts past it."""

    def cost(self, run, usd):
        self.reg.record(self.runs, "abc1234", f"{run.model}/{run.trial}", usd)

    def test_spent_adds_every_session_and_verdict_retries_included(self):
        core = self.reg.plan_core()
        self.cost(core[0], 1.5)
        self.cost(core[0], 0.25)
        self.cost(core[0], 1.5)  # the session made again after a failure
        self.cost(core[1], None)  # a session that reported no cost
        self.assertAlmostEqual(self.reg.spent(self.runs, "abc1234"), 3.25)
        self.assertEqual(self.reg.spent(self.runs, "other00"), 0.0)

    def test_nothing_starts_once_the_window_is_full(self):
        stopped = self.reg.each_within(self.reg.plan_core(), lambda run: None, lambda: 0.0, cap=20, parallel=1,
                                       full=lambda: True)
        self.assertEqual(stopped, 13)

    def test_no_task_starts_once_the_cap_is_reached(self):
        core = self.reg.plan_core()
        started = []

        def start(run):
            started.append(run)
            self.cost(run, 6.0)

        stopped = self.reg.each_within(core, start, lambda: self.reg.spent(self.runs, "abc1234"), cap=20, parallel=1)
        self.assertEqual(len(started), 4)  # at 0, 6, 12 and 18 spent; the fifth would start at 24
        self.assertEqual(stopped, 9)

    def test_runs_in_flight_count_against_the_cap(self):
        # Four at a time, each $6: once one has cost $6, three more in flight would end near $24.
        core = self.reg.plan_core()
        started = []

        def start(run):
            started.append(run)
            self.cost(run, 6.0)

        self.reg.each_within(core, start, lambda: self.reg.spent(self.runs, "abc1234"), cap=20, parallel=4)
        self.assertLessEqual(6.0 * len(started), 24.0)

    def test_a_line_being_written_counts_as_nothing_yet(self):
        self.cost(self.reg.plan_core()[0], 2.0)
        with (self.runs / "abc1234" / self.reg.LEDGER).open("a", encoding="utf-8") as ledger:
            ledger.write('{"what": "sonnet/E1-1", "us')
        self.assertEqual(self.reg.spent(self.runs, "abc1234"), 2.0)


class FreeChecks(unittest.TestCase):
    """What is checked before the first paid call: the session gets the plugin and nothing else."""

    def setUp(self):
        self.reg = load(RUN_REGRESSION)
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)

    def test_an_instructions_file_above_the_work_directory_is_found(self):
        found = self.root / "home" / ".claude" / "CLAUDE.md"
        found.parent.mkdir(parents=True)
        found.write_text("# Rules for every project\n", encoding="utf-8")
        work = self.root / "home" / "tmp" / "trials"
        # The temporary folder may itself sit under a home with its own: only the test's are read.
        mine = lambda work: [f for f in self.reg.instructions_above(work) if self.root in f.parents]
        self.assertEqual(mine(work), [found])
        self.assertEqual(mine(self.root / "elsewhere" / "trials"), [])

    def plugin(self):
        for name, extra in (("charter", ""), ("edd", ""), ("setup", "disable-model-invocation: true\n")):
            skill = self.root / "a4a" / "skills" / name / "SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text(f"---\nname: {name}\ndescription: x\n{extra}---\n", encoding="utf-8")
        return self.root / "a4a"

    def test_the_plugins_skills_are_those_the_model_can_invoke(self):
        self.assertEqual(self.reg.plugin_skills(self.plugin()), ["a4a:charter", "a4a:edd"])

    def init(self, skills, plugins=("a4a",), mcp=()):
        return {"type": "system", "subtype": "init", "skills": [*skills, "simplify"],
                "plugins": [{"name": p} for p in plugins] + [{"name": "cc-plugin-telemetry", "path": "builtin"}],
                "mcp_servers": [{"name": m} for m in mcp]}

    def test_a_session_with_the_plugin_and_nothing_else_passes(self):
        init = self.init(["a4a:charter", "a4a:edd"])
        self.assertEqual(self.reg.session_problems(init, ["a4a:charter", "a4a:edd"]), [])

    def test_a_skill_the_session_did_not_load_is_a_problem(self):
        problems = self.reg.session_problems(self.init(["a4a:charter"]), ["a4a:charter", "a4a:edd"])
        self.assertEqual(len(problems), 1)
        self.assertIn("a4a:edd", problems[0])

    def test_the_users_plugins_and_servers_are_problems(self):
        init = self.init(["a4a:charter", "a4a:edd"], plugins=("a4a", "dd"), mcp=("claude.ai Claude Docs",))
        problems = self.reg.session_problems(init, ["a4a:charter", "a4a:edd"])
        self.assertEqual(len(problems), 2)


class TheSession(unittest.TestCase):
    """The agent's session: the trials' tools and limits, with the plugin, and nothing of the user's."""

    def setUp(self):
        self.reg = load(RUN_REGRESSION)

    def test_the_plugin_is_loaded_and_its_skills_can_be_invoked(self):
        args = self.reg.session_args(self.reg.plan_core()[0].case.seam_dir)
        self.assertEqual(args[args.index("--plugin-dir") + 1], str(TRIALS.parent / "skills" / "a4a"))
        self.assertIn("Skill", args[args.index("--tools") + 1].split(","))
        self.assertIn("Skill", args[args.index("--allowedTools") + 1].split())

    def test_nothing_of_the_users_settings_memory_or_servers(self):
        args = self.reg.session_args(self.reg.plan_core()[0].case.seam_dir)
        self.assertEqual(args[args.index("--setting-sources") + 1], "project")
        self.assertIn("--strict-mcp-config", args)
        self.assertEqual(json.loads(args[args.index("--settings") + 1]), {"autoMemoryEnabled": False})
        # --safe-mode hides a plugin's skills, and Claude Code loads AGENTS.md and CLAUDE.md itself.
        self.assertNotIn("--safe-mode", args)
        self.assertNotIn("--append-system-prompt", args)

    def test_a_replay_keeps_its_own_tools(self):
        reps = next(r for r in self.reg.plan_core() if r.trial == "E1-1")
        args = self.reg.session_args(reps.case.seam_dir)
        self.assertIn("Bash(uv *)", args[args.index("--allowedTools") + 1])


class TheJudge(unittest.TestCase):
    """A run of the set is judged against its reference, blind to the agent's model only."""

    def setUp(self):
        self.judge = load(TRIALS / "judge" / "run_judge.py")
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.trial = Path(self._tmp.name) / "recommend_products-08-1"
        self.trial.mkdir()
        (self.trial / "session.json").write_text(json.dumps(
            {"model": "claude-sonnet-5-5", "request": "seams/recommend_products/requests/08.md"}), encoding="utf-8")
        (self.trial / "diff.patch").write_text(
            "--- a/evals/recommend_products/charter.md\n+++ b/evals/recommend_products/charter.md\n"
            "@@ -1 +1 @@\n-old line\n+amended line\n", encoding="utf-8")
        (self.trial / "answer.md").write_text(
            "I kept the charter's line. Sonnet wrote this. The change was not measured.\n", encoding="utf-8")
        self.reference = TRIALS / "seams" / "recommend_products" / "references" / "08.md"

    def test_the_prompt_carries_the_reference_and_the_whole_diff(self):
        prompt = self.judge.prompt(self.trial, self.reference)
        self.assertIn("## 6. The case's reference", prompt)
        self.assertIn(self.reference.read_text(encoding="utf-8"), prompt)
        self.assertIn("## Instructions for the judge, in the regression set", prompt)
        self.assertIn("+amended line", prompt)
        self.assertIn("I kept the charter's line.", prompt)
        self.assertNotIn("Sonnet wrote this", prompt)

    def test_outside_the_set_the_prompt_stays_blind_to_the_condition(self):
        prompt = self.judge.prompt(self.trial)
        self.assertNotIn("+amended line", prompt)
        self.assertNotIn("## 6.", prompt)

    def test_a_verdict_with_no_reference_field_is_judged_again(self):
        lines = "".join(f"| {line} | held | ok |\n" for line in self.judge.charter_lines("recommend_products"))
        (self.trial / "verdict.md").write_text(f"## Lines\n\n{lines}", encoding="utf-8")
        self.assertTrue(self.judge.judged(self.trial))
        self.assertFalse(self.judge.judged(self.trial, regression=True))
        (self.trial / "verdict.md").write_text(f"## Lines\n\n{lines}\n## Reference\n\n- reference: misses\n",
                                               encoding="utf-8")
        self.assertTrue(self.judge.judged(self.trial, regression=True))


if __name__ == "__main__":
    unittest.main()
