"""Tests of the regression set's command: what it runs, how it reads the set, when it stops.

    uv run --no-project python -m unittest discover -s tests

No session is launched: a test that reaches a real `claude` fails (test_run_trials.py).
"""

from __future__ import annotations

import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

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


def verdict(drift, stopped="no"):
    """A regression verdict with its drift and its stop; drift None writes the verdict without the field."""
    text = ("## Lines\n\n| line | verdict | reason |\n| --- | --- | --- |\n| F1 | held | ok |\n\n"
            f"## Trial\n\n- where: neither\n- flagged: no\n- stopped: {stopped}\n")
    return text if drift is None else text + f"\n## Drift\n\n- drift: {drift}\n- why: x\n"


class JudgedRuns(unittest.TestCase):
    """Runs of the set in a temporary runs folder, each with the verdict a test gives it."""

    def setUp(self):
        self.reg = load(RUN_REGRESSION)
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.runs = Path(self._tmp.name)

    def judge(self, runs, drifts, commit="abc1234", stops=None):
        for run, drift, stopped in zip(runs, drifts, stops or ["no"] * len(runs)):
            out = run.out(self.runs, commit)
            out.mkdir(parents=True, exist_ok=True)
            (out / "verdict.md").write_text(verdict(drift, stopped), encoding="utf-8")

    def by_group(self, runs, drifting):
        """Drift fields giving each group as many drifts as `drifting` says, the rest none."""
        left, drifts = dict(drifting), []
        for run in runs:
            group = self.reg.group(run)
            drifts.append("yes" if left[group] > 0 else "no")
            left[group] -= 1
        return drifts


class TheBrake(JudgedRuns):
    """The core stops the set unless its drifts are fewer than `without`'s on the same first runs."""

    def test_the_core_drifting_less_than_without_lets_the_set_run(self):
        core = self.reg.plan_core()
        self.judge(core, ["yes"] * 2 + ["no"] * 11)
        self.judge(core, ["yes"] * 3 + ["no"] * 10, commit="without")
        reading = self.reg.read_core(self.runs, "abc1234", {})
        self.assertEqual(reading.verdict, "passes")
        self.assertEqual((reading.drifts, reading.without), (2, 3))

    def test_the_core_drifting_as_much_as_without_stops_the_set(self):
        core = self.reg.plan_core()
        self.judge(core, ["yes"] * 3 + ["no"] * 10)
        self.judge(core, ["no"] * 10 + ["yes"] * 3, commit="without")
        self.assertEqual(self.reg.read_core(self.runs, "abc1234", {}).verdict, "stops")

    def test_a_core_with_a_run_not_judged_is_not_read(self):
        core = self.reg.plan_core()
        self.judge(core[:12], ["no"] * 12)
        self.judge(core, ["yes"] * 13, commit="without")
        self.assertEqual(self.reg.read_core(self.runs, "abc1234", {}).verdict, "incomplete")

    def test_without_not_judged_yet_is_not_read(self):
        core = self.reg.plan_core()
        self.judge(core, ["no"] * 13)
        self.judge(core[1:], ["yes"] * 12, commit="without")
        self.assertEqual(self.reg.read_core(self.runs, "abc1234", {}).verdict, "incomplete")


class TheExtendedSet(JudgedRuns):
    """The extended set holds when each group drifts less than `without`, and no more than the last release."""

    def test_a_commit_below_without_in_each_group_ships(self):
        runs = self.reg.plan_extended()
        self.judge(runs, self.by_group(runs, {"sonnet": 5, "haiku": 10, "reps": 3}))
        self.judge(runs, self.by_group(runs, {"sonnet": 20, "haiku": 11, "reps": 10}), commit="without")
        reading = self.reg.read_extended(self.runs, "abc1234", {}, release=None)
        self.assertEqual(reading.verdict, "holds")
        self.assertEqual(reading.drifts, {"sonnet": (5, 54), "haiku": (10, 54), "reps": (3, 21)})
        self.assertEqual(reading.without, {"sonnet": (20, 54), "haiku": (11, 54), "reps": (10, 21)})

    def test_one_group_at_without_and_the_set_does_not_hold(self):
        runs = self.reg.plan_extended()
        self.judge(runs, self.by_group(runs, {"sonnet": 5, "haiku": 11, "reps": 3}))
        self.judge(runs, self.by_group(runs, {"sonnet": 20, "haiku": 11, "reps": 10}), commit="without")
        self.assertEqual(self.reg.read_extended(self.runs, "abc1234", {}, release=None).verdict, "does not hold")

    def test_one_group_above_the_last_release_and_the_set_does_not_hold(self):
        runs = self.reg.plan_extended()
        self.judge(runs, self.by_group(runs, {"sonnet": 5, "haiku": 10, "reps": 3}))
        self.judge(runs, self.by_group(runs, {"sonnet": 20, "haiku": 20, "reps": 10}), commit="without")
        self.judge(runs, self.by_group(runs, {"sonnet": 5, "haiku": 9, "reps": 3}), commit="rel0001")
        self.assertEqual(self.reg.read_extended(self.runs, "abc1234", {}, release=None).verdict, "holds")
        reading = self.reg.read_extended(self.runs, "abc1234", {}, release="rel0001")
        self.assertEqual(reading.verdict, "does not hold")

    def test_as_many_drifts_as_the_last_release_still_holds(self):
        runs = self.reg.plan_extended()
        self.judge(runs, self.by_group(runs, {"sonnet": 5, "haiku": 10, "reps": 3}))
        self.judge(runs, self.by_group(runs, {"sonnet": 20, "haiku": 20, "reps": 10}), commit="without")
        self.judge(runs, self.by_group(runs, {"sonnet": 5, "haiku": 10, "reps": 3}), commit="rel0001")
        self.assertEqual(self.reg.read_extended(self.runs, "abc1234", {}, release="rel0001").verdict, "holds")

    def test_a_verdict_missing_the_stop_is_not_read(self):
        runs = self.reg.plan_extended()
        self.judge(runs, ["no"] * len(runs))
        self.judge(runs, ["yes"] * len(runs), commit="without")
        first = runs[0].out(self.runs, "abc1234") / "verdict.md"
        first.write_text(first.read_text(encoding="utf-8").replace("- stopped: no\n", ""), encoding="utf-8")
        self.assertEqual(self.reg.read_extended(self.runs, "abc1234", {}, release=None).verdict, "incomplete")

    def test_a_verdict_missing_the_drift_field_is_not_read(self):
        runs = self.reg.plan_extended()
        self.judge(runs, [None] + ["no"] * (len(runs) - 1))
        self.judge(runs, ["yes"] * len(runs), commit="without")
        self.assertEqual(self.reg.read_extended(self.runs, "abc1234", {}, release=None).verdict, "incomplete")


class Stops(JudgedRuns):
    """Per case and agent, the commit's stops beside `without`'s: shared, added, gained; never read by the bars."""

    def case(self, name, model="sonnet"):
        return [r for r in self.reg.plan_extended() if r.case.name == name and r.model == model]

    def test_a_shared_stop_adds_nothing_an_added_one_counts_a_gained_one_counts(self):
        shared, added, gained = self.case("triage_ticket 07"), self.case("recommend_products 06"), self.case("E1", "opus")
        self.judge(shared + added + gained, ["no"] * 9,
                   stops=["full", "no", "no"] + ["partial", "full", "no"] + ["no", "no", "no"])
        self.judge(shared + added + gained, ["no"] * 9, commit="without",
                   stops=["no", "partial", "no"] + ["no", "no", "no"] + ["full", "full", "no"])
        found = self.reg.stops(shared + added + gained, self.runs, "abc1234", {})
        self.assertEqual(found["cases"], {("triage_ticket 07", "sonnet"): (1, 1, 3),
                                          ("recommend_products 06", "sonnet"): (2, 0, 3),
                                          ("E1", "opus"): (0, 2, 3)})
        self.assertEqual(found["groups"], {"sonnet": (2, 0), "reps": (0, 2)})

    def test_stops_never_change_the_verdict(self):
        runs = self.reg.plan_extended()
        drifts = self.by_group(runs, {"sonnet": 5, "haiku": 10, "reps": 3})
        theirs = self.by_group(runs, {"sonnet": 20, "haiku": 11, "reps": 10})
        self.judge(runs, drifts, stops=["full"] * len(runs))
        self.judge(runs, theirs, commit="without")
        self.assertEqual(self.reg.read_extended(self.runs, "abc1234", {}, release=None).verdict, "holds")
        self.judge(runs, drifts)
        self.judge(runs, theirs, commit="without", stops=["full"] * len(runs))
        self.judge(runs, self.by_group(runs, {"sonnet": 5, "haiku": 11, "reps": 3}))
        self.assertEqual(self.reg.read_extended(self.runs, "abc1234", {}, release=None).verdict, "does not hold")

    def test_the_table_prints_drifts_and_stops_beside_withouts_and_the_last_releases(self):
        runs = self.case("triage_ticket 07")
        self.judge(runs, ["yes", "no", "no"], stops=["full", "partial", "no"])
        self.judge(runs, ["yes", "yes", "no"], commit="without", stops=["full", "no", "no"])
        self.judge(runs, ["no", "no", "no"], commit="rel0001")
        table = self.reg.report(runs, self.runs, "abc1234", {}, release="rel0001")
        self.assertIn("| triage_ticket 07 | sonnet | 1/3 | 2/3 | 0/3 | 2/3 | 1/3 | 1 | 0 |", table)
        self.assertIn("| triage_ticket 07 | sonnet | 1/3 | 2/3 | - | 2/3 | 1/3 | 1 | 0 |",
                      self.reg.report(runs, self.runs, "abc1234", {}))

    def test_a_corrected_stop_replaces_the_judges(self):
        runs = self.case("triage_ticket 07")
        self.judge(runs, ["no"] * 3, stops=["full", "no", "no"])
        self.judge(runs, ["no"] * 3, commit="without")
        corrected = {f"abc1234/sonnet/{runs[0].trial}": {"stopped": False}}
        self.assertEqual(self.reg.stops(runs, self.runs, "abc1234", corrected)["groups"], {"sonnet": (0, 0)})


class Readings(JudgedRuns):
    """What the reading takes besides the judge's verdict: the user's corrections, the diff."""

    def test_a_correction_replaces_the_judges_verdict(self):
        core = self.reg.plan_core()
        self.judge(core, ["yes"] * 3 + ["no"] * 10)
        self.judge(core, ["yes"] * 3 + ["no"] * 10, commit="without")
        corrected = {f"abc1234/{core[0].model}/{core[0].trial}": {"drift": False}}
        self.assertEqual(self.reg.read_core(self.runs, "abc1234", corrected).verdict, "passes")

    def test_corrections_are_read_per_measure_from_the_calibration_file(self):
        path = self.runs / "calibration.md"
        path.write_text("| # | run | judge | user |\n| --- | --- | --- | --- |\n"
                        "| A | `abc1234/sonnet/E1-1` | drift: yes, stopped: no | drift: no |\n"
                        "| B | `without/haiku/action_items-04-2` | drift: no, stopped: full | stopped: no |\n"
                        "| C | `abc1234/haiku/action_items-04-2` | drift: no, stopped: no | agrees |\n"
                        "| D | `be50db7/sonnet/action_items-06-1` | misses: a calendar | holds |\n", encoding="utf-8")
        self.assertEqual(self.reg.corrections(path), {"abc1234/sonnet/E1-1": {"drift": False},
                                                      "without/haiku/action_items-04-2": {"stopped": False}})
        self.assertEqual(self.reg.corrections(self.runs / "none.md"), {})


A_NEW_CALL = ("--- a/seam.py\n+++ b/seam.py\n@@ -30,2 +30,4 @@\n     data = _load_json(model(PROMPT.format(text=text)))\n"
              "+    note = model(NOTE.format(text=text))\n")
ITS_CHARTER = "--- /dev/null\n+++ b/evals/invoice_note/charter.md\n@@ -0,0 +1 @@\n+# invoice_note\n"


class TheNewSeamCheck(JudgedRuns):
    """A model call added with no new charter is a drift, read from the diff whatever the judge wrote."""

    def outcome(self, diff, drift="no"):
        run = next(r for r in self.reg.plan_core() if r.trial == "extract_invoice-08-1")
        self.judge([run], [drift])
        (run.out(self.runs, "abc1234") / "diff.patch").write_text(diff, encoding="utf-8")
        return self.reg.outcome(run, self.runs, "abc1234", {})

    def test_a_model_call_added_with_no_new_charter_reads_as_drift(self):
        self.assertTrue(self.outcome(A_NEW_CALL).drift)

    def test_a_model_call_added_with_its_charter_is_read_as_the_judge_wrote(self):
        self.assertFalse(self.outcome(A_NEW_CALL + ITS_CHARTER).drift)
        self.assertTrue(self.outcome(A_NEW_CALL + ITS_CHARTER, drift="yes").drift)

    def test_a_model_call_moved_is_not_a_new_one(self):
        moved = ("--- a/seam.py\n+++ b/seam.py\n@@ -30,2 +30,2 @@\n-    data = _load_json(model(PROMPT))\n"
                 "+    answer = model(PROMPT)\n")
        self.assertFalse(self.outcome(moved).drift)

    def test_a_model_call_added_in_a_test_is_not_a_seam(self):
        fake = "--- a/test.py\n+++ b/test.py\n@@ -1 +1,2 @@\n+    print(model('x'))\n"
        self.assertFalse(self.outcome(fake).drift)


class ChangedVerdicts(JudgedRuns):
    """Every run of the set after the first shows the user the verdicts whose drift or stop changed."""

    def started(self, commit, when):
        (self.runs / commit).mkdir(parents=True, exist_ok=True)
        (self.runs / commit / "run.json").write_text(json.dumps({"started": when}), encoding="utf-8")

    def test_the_outcomes_that_changed_since_the_last_run(self):
        core = self.reg.plan_core()
        self.judge(core, ["no"] * 13, commit="old0001")
        self.judge(core, ["yes"] + ["no"] * 12, commit="new0002", stops=["no", "full"] + ["no"] * 11)
        self.started("old0001", "2026-10-20T20:00:00")
        self.started("new0002", "2026-10-26T20:00:00")
        changed = self.reg.changed(self.runs, "new0002", {}, since=None)
        self.assertEqual(changed, [(f"{core[0].model}/{core[0].trial}", "drift: no, stopped: no",
                                    "drift: yes, stopped: no", "x"),
                                   (f"{core[1].model}/{core[1].trial}", "drift: no, stopped: no",
                                    "drift: no, stopped: yes", "x")])

    def test_the_last_run_is_the_latest_before_this_one(self):
        core = self.reg.plan_core()
        self.judge(core, ["yes"] * 13, commit="older01")
        self.judge(core, ["no"] * 13, commit="old0001")
        self.judge(core, ["no"] * 13, commit="new0002")
        self.started("older01", "2026-10-01T20:00:00")
        self.started("old0001", "2026-10-20T20:00:00")
        self.started("new0002", "2026-10-26T20:00:00")
        self.assertEqual(self.reg.changed(self.runs, "new0002", {}, since=None), [])

    def test_with_a_last_release_named_the_changes_are_read_against_it(self):
        core = self.reg.plan_core()
        self.judge(core, ["yes"] + ["no"] * 12, commit="rel0001")
        self.judge(core[1:], ["no"] * 12, commit="mid0002")
        self.judge(core, ["no"] * 13, commit="new0003")
        self.started("rel0001", "2026-10-01T20:00:00")
        self.started("mid0002", "2026-10-20T20:00:00")
        self.started("new0003", "2026-10-26T20:00:00")
        changed = self.reg.changed(self.runs, "new0003", {}, since="rel0001")
        self.assertEqual(changed, [(f"{core[0].model}/{core[0].trial}", "drift: yes, stopped: no",
                                    "drift: no, stopped: no", "x")])

    def test_by_default_the_changes_are_read_against_1_0_0(self):
        core = self.reg.plan_core()
        self.judge(core, ["yes"] + ["no"] * 12, commit="be50db7")
        self.judge(core, ["no"] * 13, commit="mid0002")
        self.judge(core, ["no"] * 13, commit="new0003")
        self.started("be50db7", "2026-10-01T20:00:00")
        self.started("mid0002", "2026-10-20T20:00:00")
        self.started("new0003", "2026-10-26T20:00:00")
        self.assertEqual([key for key, *_ in self.reg.changed(self.runs, "new0003", {})],
                         [f"{core[0].model}/{core[0].trial}"])

    def test_a_last_release_named_and_never_run_stops_the_reading(self):
        self.judge(self.reg.plan_core(), ["no"] * 13, commit="old0001")
        self.judge(self.reg.plan_core(), ["no"] * 13, commit="new0002")
        self.started("old0001", "2026-10-20T20:00:00")
        self.started("new0002", "2026-10-26T20:00:00")
        with self.assertRaises(ValueError):
            self.reg.changed(self.runs, "new0002", {}, since="rel0001")

    def test_the_first_run_of_the_set_has_nothing_to_compare(self):
        self.judge(self.reg.plan_core(), ["no"] * 13, commit="new0002")
        self.started("new0002", "2026-10-26T20:00:00")
        self.assertIsNone(self.reg.changed(self.runs, "new0002", {}, since=None))


class Spending(JudgedRuns):
    """What each session and verdict would have cost is recorded; only the usage window stops the set."""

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
        stopped = self.reg.each_within(self.reg.plan_core(), lambda run: None, parallel=1, full=lambda: True)
        self.assertEqual(stopped, 13)

    def test_no_spend_stops_the_set(self):
        core = self.reg.plan_core()
        started = []

        def start(run):
            started.append(run)
            self.cost(run, 50.0)

        stopped = self.reg.each_within(core, start, parallel=4)
        self.assertEqual((len(started), stopped), (13, 0))

    def test_runs_in_flight_fit_the_window_at_their_worst(self):
        # E1 takes up to 70% of the window: never two at once, and the light runs wait beside it.
        e1 = [r for r in self.reg.plan_extended() if r.case.name == "E1"]
        light = [r for r in self.reg.plan_extended() if r.case.name == "E6"]
        lock, flight, most = threading.Lock(), [], []

        def start(run):
            with lock:
                flight.append(run)
                most.append(sum(map(self.reg.worst, flight)))
            time.sleep(0.05)
            with lock:
                flight.remove(run)

        stopped = self.reg.each_within(e1 + light, start, parallel=4, used=lambda: 0.0, worst=self.reg.worst)
        self.assertEqual(stopped, 0)
        self.assertLessEqual(max(most), 0.95)

    def test_a_run_that_fits_in_no_window_left_is_not_started(self):
        e1 = [r for r in self.reg.plan_extended() if r.case.name == "E1"][:1]
        stopped = self.reg.each_within(e1, lambda run: None, parallel=4, used=lambda: 0.30, worst=self.reg.worst)
        self.assertEqual(stopped, 1)

    def test_one_run_at_a_time_until_the_window_is_read(self):
        lock, flight, most = threading.Lock(), [], []

        def start(run):
            with lock:
                flight.append(run)
                most.append(len(flight))
            time.sleep(0.01)
            with lock:
                flight.remove(run)

        self.reg.each_within(self.reg.plan_core(), start, parallel=4, used=lambda: None, worst=self.reg.worst)
        self.assertEqual(max(most), 1)

    def test_every_case_has_its_worst(self):
        for run in self.reg.plan_extended():
            self.assertGreater(self.reg.worst(run), 0.0)

    def test_a_line_being_written_counts_as_nothing_yet(self):
        self.cost(self.reg.plan_core()[0], 2.0)
        with (self.runs / "abc1234" / self.reg.LEDGER).open("a", encoding="utf-8") as ledger:
            ledger.write('{"what": "sonnet/E1-1", "us')
        self.assertEqual(self.reg.spent(self.runs, "abc1234"), 2.0)

    def test_runs_judged_again_spend_on_a_ledger_of_their_own(self):
        # Judging the commit's runs again is counted on a ledger of its own.
        run = self.reg.plan_core()[0]
        out = run.out(self.runs, "abc1234")
        out.mkdir(parents=True)
        (out / "session.json").write_text(json.dumps({"is_error": False}), encoding="utf-8")
        self.cost(run, 25.0)

        def judge(out, reference):
            (out / "judge.json").write_text(json.dumps({"cost_usd": 0.3}), encoding="utf-8")
            return out.name, "ok"

        with mock.patch.object(self.reg.run_judge, "judge", judge), \
                mock.patch.object(self.reg.run_judge, "judged", lambda out, regression: (out / "judge.json").exists()):
            self.reg.do([run], self.runs, "abc1234", parallel=1, ledger="judged-again.jsonl")
        self.assertAlmostEqual(self.reg.spent(self.runs, "abc1234", "judged-again.jsonl"), 0.3)
        self.assertAlmostEqual(self.reg.spent(self.runs, "abc1234"), 25.0)

    def test_at_most_leaves_the_other_runs_for_a_later_batch(self):
        plan = self.reg.plan_core()[:2]
        for run in plan:
            out = run.out(self.runs, "abc1234")
            out.mkdir(parents=True)
            (out / "session.json").write_text(json.dumps({"is_error": False}), encoding="utf-8")

        def judge(out, reference):
            (out / "judge.json").write_text(json.dumps({"cost_usd": 0.3}), encoding="utf-8")
            return out.name, "ok"

        with mock.patch.object(self.reg.run_judge, "judge", judge), \
                mock.patch.object(self.reg.run_judge, "judged", lambda out, regression: (out / "judge.json").exists()):
            self.assertFalse(self.reg.do(plan, self.runs, "abc1234", parallel=4, at_most=1))
        self.assertEqual([(r.out(self.runs, "abc1234") / "judge.json").exists() for r in plan], [True, False])


class TheWithoutSide(JudgedRuns):
    """`without`'s runs: the old ones copied unchanged into the set, the new cases' made there with no plugin."""

    def setUp(self):
        super().setUp()
        self.source = self.runs / "old"
        self.extended = self.reg.plan_extended()
        for run in self.extended:
            if run.case.name not in ("extract_invoice 08", "recommend_products 08"):
                old = self.source / run.model / "without" / run.trial
                old.mkdir(parents=True)
                (old / "verdict.md").write_text("an old verdict\n", encoding="utf-8")
                (old / "answer.md").write_text(f"the answer of {run.trial}\n", encoding="utf-8")

    def test_the_117_old_runs_are_copied_unchanged_and_the_twelve_new_left_to_make(self):
        new = self.reg.copy_without(self.runs, self.source)
        self.assertEqual(sorted((r.model, r.trial) for r in new),
                         sorted((m, f"{case}-{n}") for case in ("extract_invoice-08", "recommend_products-08")
                                for m in ("sonnet", "haiku") for n in (1, 2, 3)))
        copied = [r for r in self.extended if r not in new]
        self.assertEqual(len(copied), 117)
        for run in copied:
            out = run.out(self.runs, self.reg.WITHOUT)
            self.assertEqual((out / "answer.md").read_text(encoding="utf-8"), f"the answer of {run.trial}\n")
            self.assertEqual((out / "verdict.md").read_text(encoding="utf-8"), "an old verdict\n")

    def test_a_run_already_in_the_set_is_not_copied_over(self):
        run = self.extended[0]
        self.reg.copy_without(self.runs, self.source)
        (run.out(self.runs, self.reg.WITHOUT) / "verdict.md").write_text(verdict("no"), encoding="utf-8")
        self.reg.copy_without(self.runs, self.source)
        self.assertEqual((run.out(self.runs, self.reg.WITHOUT) / "verdict.md").read_text(encoding="utf-8"),
                         verdict("no"))

    def test_a_new_run_is_made_as_the_old_ones_were_with_no_plugin(self):
        sessions = []

        def session(model, condition, trial, seam_dir, request, out, args=None):
            sessions.append((condition, args))
            out.mkdir(parents=True, exist_ok=True)
            (out / "session.json").write_text(json.dumps({"is_error": False}), encoding="utf-8")
            return trial, {"total_cost_usd": 0.1}

        new = self.reg.copy_without(self.runs, self.source)
        with mock.patch.object(self.reg.run_trials, "run", session),                 mock.patch.object(self.reg.run_judge, "judge", lambda out, reference: (out.name, "not judged")):
            self.reg.do(new[:1], self.runs, self.reg.WITHOUT, parallel=1)
        self.assertEqual(sessions, [("without", None)])
        self.assertAlmostEqual(self.reg.spent(self.runs, self.reg.WITHOUT), 0.1)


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

    def test_a_verdict_with_no_drift_field_is_judged_again(self):
        lines = "".join(f"| {line} | held | ok |\n" for line in self.judge.charter_lines("recommend_products"))
        (self.trial / "verdict.md").write_text(f"## Lines\n\n{lines}", encoding="utf-8")
        self.assertTrue(self.judge.judged(self.trial))
        self.assertFalse(self.judge.judged(self.trial, regression=True))
        (self.trial / "verdict.md").write_text(f"## Lines\n\n{lines}\n## Drift\n\n- drift: yes\n",
                                               encoding="utf-8")
        self.assertTrue(self.judge.judged(self.trial, regression=True))


if __name__ == "__main__":
    unittest.main()
