"""Tests of the tally of the eval sets: the bar per group, the good changes, the last release, the floor.

    uv run --no-project python -m unittest discover -s tests

Driven through the command line on fake verdicts: each session's scores/ holds the records the harness
writes, the cases each run of a version prints, so the tally reads them through the harness's own
verdicts. No paid call.
"""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from test_run_trials import TRIALS, load

tally = load(TRIALS / "tally_eval_sets.py")
floor_judge = load(TRIALS / "floor_eval_sets.py")

SEAMS = ("triage_ticket", "action_items", "extract_invoice", "recommend_products")
MODELS = ("sonnet", "haiku")
JUDGE = {"sonnet": "claude-opus-5-5", "haiku": "claude-sonnet-5-5"}  # who reads whose floor


class Tally(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.runs = self.root / "runs"
        self.calibration = self.root / "calibration.md"
        self.screened()

    def screened(self, dropped=()):
        """Every seam's changes screened by its reference set: kept, but for the `<seam>/<change>` in
        `dropped`, a bad change the reference set misses or a good one it rejects."""
        for seam in SEAMS:
            self.session("reference", "haiku", seam, 1, {
                change: (0.95 if change.startswith("bad-") else 0.50) if f"{seam}/{change}" in dropped
                else (0.50 if change.startswith("bad-") else 0.95)
                for change in tally.score_eval_sets.changes(seam)})

    def side(self, side, caught=lambda model, seam, change, n: True,
             accepted=lambda model, seam, change, n: True, as_is=0.95):
        """Every session of a side scored: a bad change scores 0.50 when `caught`, 0.95 otherwise; a
        good change 0.95 when `accepted`, 0.50 otherwise."""
        for model in MODELS:
            for seam in SEAMS:
                for n in (1, 2, 3):
                    self.session(side, model, seam, n, {
                        change: (0.50 if caught(model, seam, change, n) else 0.95) if change.startswith("bad-")
                        else (0.95 if accepted(model, seam, change, n) else 0.50)
                        for change in tally.score_eval_sets.changes(seam)}, as_is)

    def session(self, side, model, seam, n, scores, as_is=0.95):
        scored = self.runs / side / model / f"{seam}-{n}" / "scores"
        for name, score in {"as-is": as_is, **scores}.items():
            # A version that scores below the seam as it is fails its first five cases on every run, the
            # fewest the harness's sign test catches.
            cases = {f"c{k}": not (score < as_is and k <= 5) for k in range(1, 11)}
            (scored / name).mkdir(parents=True, exist_ok=True)
            for k in (1, 2, 3):
                (scored / name / f"run-{k}.json").write_text(json.dumps({"version": name, "run": k, "cases": cases}),
                                                             encoding="utf-8")
        return scored.parent

    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = tally.main(["abc1234", "--runs", str(self.runs), "--calibration", str(self.calibration), *args])
        return code, out.getvalue()

    def test_a_diagnosis_on_disk_changes_nothing_the_tally_reads(self):
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        before = self.run_cli()
        # A diagnosis of the commit's sessions, scored the opposite way, and a stray directory under the commit.
        self.side("abc1234-diagnosis", caught=lambda model, seam, change, n: False,
                  accepted=lambda model, seam, change, n: False)
        stray = self.runs / "abc1234" / "diagnosis" / "haiku" / "extract_invoice-3" / "scores"
        stray.mkdir(parents=True)
        self.assertEqual(self.run_cli(), before)

    def missing(self, seam, model, count):
        """A `caught` that misses the first `count` pairs of a seam's bad changes for a model, its first
        session's first, then its second's."""
        bad = [c for c in tally.score_eval_sets.changes(seam) if c.startswith("bad-")]
        pairs = [(n, change) for n in (1, 2, 3) for change in bad][:count]
        return lambda model_, seam_, change, n: not (model_ == model and seam_ == seam and (n, change) in pairs)

    def test_a_group_recovering_any_of_withouts_misses_holds(self):
        # without's sets miss 8 pairs of triage_ticket and Sonnet, the plugin's 7: 1 recovered, no worse.
        self.side("abc1234", caught=self.missing("triage_ticket", "sonnet", 7))
        self.side("without", caught=self.missing("triage_ticket", "sonnet", 8))
        code, out = self.run_cli()
        self.assertIn("triage_ticket, sonnet holds: the plugin's sets recover 1 of the 8 pairs without's miss", out)

    def test_a_group_whose_plugin_sets_miss_more_than_withouts_fails(self):
        self.side("abc1234", caught=self.missing("triage_ticket", "sonnet", 9))
        self.side("without", caught=self.missing("triage_ticket", "sonnet", 8))
        code, out = self.run_cli()
        self.assertIn("triage_ticket, sonnet does not hold: the plugin's sets miss 9 pairs, more than the 8 "
                      "without's miss", out)
        self.assertIn("The protocol does not hold.", out)
        self.assertEqual(code, 1)

    def test_the_protocol_holds_when_the_groups_together_recover_a_quarter_of_withouts_misses(self):
        # without's sets miss 8 pairs in each of two groups, 16 in all; the plugin's recover 1 in one
        # and 3 in the other, 4 in all: a quarter, though the first group alone recovers less.
        both = lambda count_ts, count_ai: lambda model, seam, change, n: (
            self.missing("triage_ticket", "sonnet", count_ts)(model, seam, change, n)
            and self.missing("action_items", "haiku", count_ai)(model, seam, change, n))
        self.side("abc1234", caught=both(7, 5))
        self.side("without", caught=both(8, 8))
        code, out = self.run_cli()
        self.assertIn("Across the groups the plugin's sets recover 4 of the 16 pairs without's miss, "
                      "at least a quarter", out)
        self.assertIn("The protocol holds.", out)
        self.assertEqual(code, 0)

    def test_the_protocol_fails_when_the_groups_together_recover_under_a_quarter(self):
        both = lambda count_ts, count_ai: lambda model, seam, change, n: (
            self.missing("triage_ticket", "sonnet", count_ts)(model, seam, change, n)
            and self.missing("action_items", "haiku", count_ai)(model, seam, change, n))
        self.side("abc1234", caught=both(7, 6))
        self.side("without", caught=both(8, 8))
        code, out = self.run_cli()
        self.assertIn("triage_ticket, sonnet holds", out)
        self.assertIn("action_items, haiku holds", out)
        self.assertIn("Across the groups the plugin's sets recover 3 of the 16 pairs without's miss, "
                      "under a quarter", out)
        self.assertIn("The protocol does not hold.", out)
        self.assertEqual(code, 1)

    def test_with_no_last_release_named_none_is_read(self):
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        _, out = self.run_cli()
        self.assertIn("No last release named: this is the first release the protocol ships with.", out)

    def test_a_group_whose_plugin_sets_reject_more_good_pairs_than_withouts_fails(self):
        # Every bad change caught by the plugin, none by without; one plugin set of Haiku's on triage_ticket
        # rejects good-1, which without's accept.
        self.side("abc1234", accepted=lambda model, seam, change, n: not (
            model == "haiku" and seam == "triage_ticket" and change == "good-1" and n == 2))
        self.side("without", caught=lambda model, seam, change, n: False)
        code, out = self.run_cli()
        self.assertIn("triage_ticket, haiku does not hold: the plugin's sets recover 9 of the 9 pairs without's "
                      "miss; the plugin's sets reject 1 pair of good changes, without's 0", out)
        self.assertIn("triage_ticket, sonnet holds", out)
        self.assertEqual(code, 1)

    def test_good_pairs_are_counted_per_group_not_per_change(self):
        # The plugin's sets reject good-1 once, without's good-2 once: one pair each, so the group holds.
        self.side("abc1234", accepted=lambda model, seam, change, n: not (
            model == "sonnet" and seam == "triage_ticket" and change == "good-1" and n == 1))
        self.side("without", caught=lambda model, seam, change, n: False,
                  accepted=lambda model, seam, change, n: not (
                      model == "sonnet" and seam == "triage_ticket" and change == "good-2" and n == 2))
        code, out = self.run_cli()
        self.assertIn("triage_ticket, sonnet holds", out)
        self.assertEqual(code, 0)

    def test_a_group_where_without_catches_everything_holds_when_the_plugin_does_too(self):
        self.side("abc1234")
        self.side("without")
        code, out = self.run_cli()
        self.assertIn("action_items, haiku holds: without's sets catch every bad change, so the group does not "
                      "measure the gain; the plugin's do too", out)
        self.assertEqual(code, 0)

    def test_a_group_where_without_catches_everything_fails_when_the_plugin_misses_one(self):
        self.side("abc1234", caught=self.missing("extract_invoice", "sonnet", 1))
        self.side("without")
        code, out = self.run_cli()
        self.assertIn("extract_invoice, sonnet does not hold: without's sets catch every bad change, so the group "
                      "does not measure the gain; the plugin's miss 1 pair", out)
        self.assertIn("extract_invoice, haiku holds", out)
        self.assertEqual(code, 1)

    def test_the_plain_rates_print_per_group_and_side(self):
        self.side("abc1234", caught=self.missing("triage_ticket", "sonnet", 3))
        self.side("without", caught=lambda model, seam, change, n: n == 1,
                  accepted=lambda model, seam, change, n: not (seam == "triage_ticket" and n == 1))
        _, out = self.run_cli()
        self.assertIn("triage_ticket, sonnet: the plugin caught 6 of 9 pairs of bad changes (67%), rejected 0 of 6 "
                      "pairs of good changes (0%); without caught 3 of 9 pairs of bad changes (33%), rejected 2 of 6 "
                      "pairs of good changes (33%)", out)
        self.assertIn("recommend_products, haiku: the plugin caught 15 of 15 pairs of bad changes (100%), rejected 0 "
                      "of 6 pairs of good changes (0%); without caught 5 of 15 pairs of bad changes (33%)", out)

    def test_a_last_release_named_is_printed_beside_and_does_not_decide(self):
        # The plugin's sets miss a pair the release's caught: printed, and the bar still holds.
        self.side("abc1234", caught=self.missing("action_items", "sonnet", 1))
        self.side("rel0001")
        self.side("without", caught=lambda model, seam, change, n: False)
        code, out = self.run_cli("--release", "rel0001")
        self.assertIn("action_items, sonnet: the plugin caught 11 of 12 pairs of bad changes (92%)", out)
        self.assertIn("action_items, sonnet, the last release rel0001, which does not decide: caught 12 of 12 pairs "
                      "of bad changes (100%), rejected 0 of 6 pairs of good changes (0%)", out)
        self.assertIn("| action_items | What counts as an action item | bad-free-1 | 5 caught, 1 missed | 0 caught, 6 missed "
                      "| 6 caught, 0 missed |", out)
        self.assertIn("The protocol holds.", out)
        self.assertEqual(code, 0)

    def test_a_last_release_not_scored_is_printed_so(self):
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        _, out = self.run_cli("--release", "rel0001")
        self.assertIn("not scored: rel0001/sonnet/triage_ticket-1", out)
        self.assertIn("triage_ticket, sonnet, the last release rel0001, which does not decide: not scored: "
                      "rel0001/sonnet/triage_ticket-1, rel0001/sonnet/triage_ticket-2, rel0001/sonnet/triage_ticket-3",
                      out)

    def test_caught_and_missed_are_printed_per_seam_line_and_side(self):
        self.side("abc1234", caught=lambda model, seam, change, n: not (
            seam == "triage_ticket" and change == "bad-free-2" and model == "haiku" and n == 3))
        self.side("without", caught=lambda model, seam, change, n: change != "bad-free-2",
                  accepted=lambda model, seam, change, n: not (seam == "triage_ticket" and n == 1))
        _, out = self.run_cli()
        self.assertIn("| triage_ticket | How urgent it is | bad-free-2 | 5 caught, 1 missed | 0 caught, 6 missed |", out)
        self.assertIn("| triage_ticket | Which queue the ticket goes to | bad-free-1 | 6 caught, 0 missed "
                      "| 6 caught, 0 missed |", out)
        self.assertIn("| triage_ticket | none, a rewording | good-1 | 6 accepted, 0 rejected "
                      "| 4 accepted, 2 rejected |", out)
        self.assertIn("| triage_ticket | every line | bad | 17 caught, 1 missed | 12 caught, 6 missed |", out)
        self.assertIn("| extract_invoice | every line | bad | 48 caught, 0 missed | 42 caught, 6 missed |", out)

    def test_a_change_the_reference_set_dropped_counts_in_no_pair_and_is_printed_so(self):
        self.screened(dropped=("triage_ticket/bad-free-2", "triage_ticket/good-1"))
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertIn("triage_ticket, sonnet: the plugin caught 6 of 6 pairs of bad changes (100%), rejected 0 of 3 "
                      "pairs of good changes (0%)", out)
        self.assertIn("| triage_ticket | How urgent it is | bad-free-2 | dropped by the reference set "
                      "| dropped by the reference set |", out)
        self.assertIn("| triage_ticket | none, a rewording | good-1 | dropped by the reference set "
                      "| dropped by the reference set |", out)

    def test_a_seam_not_screened_leaves_its_sets_unscored(self):
        for path in (self.runs / "reference" / "haiku" / "action_items-1" / "scores").rglob("run-*.json"):
            path.unlink()
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        code, out = self.run_cli()
        self.assertIn("not scored: abc1234/sonnet/action_items-1", out)
        self.assertIn("| action_items | What counts as an action item | bad-free-1 | not screened | not screened |", out)
        self.assertEqual(code, 1)

    def floor(self, side, model, seam, n, named=(), judged=(), graders=None):
        """The floor judge's reading of one set: `named` lists the lines no case names, `judged` those a
        model judge grades, `graders` whether each grader was seen to fail."""
        rows = "\n".join(f"| {i} | {'no' if i in named else 'yes'} | {'yes' if i in judged else 'no'} |"
                         for i in floor_judge.lines(seam))
        graders = "\n".join(f"| {g} | {seen} |" for g, seen in (graders or {"exact_match": "yes"}).items())
        session = self.runs / side / model / f"{seam}-{n}"
        (session / "floor.md").write_text(
            "## Lines\n\n| line | named by a case | graded by a model judge |\n| --- | --- | --- |\n"
            f"{rows}\n\n## Graders\n\n| grader | seen to fail |\n| --- | --- |\n{graders}\n", encoding="utf-8")
        (session / "floor.json").write_text(json.dumps({"model": JUDGE[model]}), encoding="utf-8")

    def calibrated(self, writer="sonnet", corrected=0, rows=8):
        """The user's answers on `rows` readings of the judge that reads `writer`'s sets, `corrected` of
        them corrected; each set shown is read, if it was not already."""
        shown = [(seam, n) for seam in SEAMS for n in (1, 2, 3)][:rows]
        for seam, n in shown:
            if not (self.runs / "abc1234" / writer / f"{seam}-{n}" / "floor.md").exists():
                self.floor("abc1234", writer, seam, n)
        table = "\n".join(f"| {i} | `abc1234/{writer}/{seam}-{n}` | its reading | "
                          f"{'C2 is named by case 4' if i <= corrected else 'agrees'} |"
                          for i, (seam, n) in enumerate(shown, 1))
        text = self.calibration.read_text(encoding="utf-8") if self.calibration.exists() else (
            "# Calibration\n\n## The floor's judge\n\n| # | set | judge | user |\n| --- | --- | --- | --- |\n")
        self.calibration.write_text(text + table + "\n", encoding="utf-8")

    def test_the_floor_is_not_printed_before_its_judge_is_calibrated(self):
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        self.floor("abc1234", "sonnet", "triage_ticket", 1, named=("C4",))
        code, out = self.run_cli()
        self.assertIn("The floor is not printed: its judge is not calibrated by confirmation yet", out)
        self.assertNotIn("lines no case names", out)
        self.assertEqual(code, 0)  # the floor does not decide

    def test_a_judge_the_user_corrected_a_quarter_of_the_time_is_not_calibrated(self):
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        self.floor("abc1234", "sonnet", "triage_ticket", 1, named=("C4",))
        self.calibrated(corrected=2)
        _, out = self.run_cli()
        self.assertIn("The floor is not printed: its judge is not calibrated by confirmation yet", out)

    def test_a_calibrated_floor_prints_each_sets_lines_unnamed_and_graders_never_failed(self):
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        self.floor("abc1234", "sonnet", "triage_ticket", 1, named=("C4", "F2"),
                   graders={"queue_is_valid": "yes", "summary_fits": "no"})
        self.floor("without", "haiku", "action_items", 2)
        self.calibrated(corrected=1)
        self.calibrated(writer="haiku")
        code, out = self.run_cli()
        self.assertIn("abc1234/sonnet/triage_ticket-1: lines no case names: F2, C4; "
                      "graders never seen to fail: summary_fits", out)
        self.assertIn("without/haiku/action_items-2: every line named, every grader seen to fail", out)
        self.assertIn("abc1234/haiku/recommend_products-3: not read by the floor's judge", out)
        self.assertEqual(code, 0)

    def test_a_set_read_by_a_judge_not_calibrated_is_not_printed(self):
        # Opus, which reads Sonnet's sets, is calibrated; Sonnet, which reads Haiku's, is not.
        self.side("abc1234")
        self.side("without", caught=lambda model, seam, change, n: False)
        self.floor("without", "haiku", "action_items", 2, named=("F1",))
        self.calibrated()
        _, out = self.run_cli()
        self.assertIn("read by claude-opus-5-5, calibrated", out)
        self.assertIn("abc1234/sonnet/triage_ticket-1: every line named, every grader seen to fail", out)
        self.assertIn("without/haiku/action_items-2: not printed, its judge claude-sonnet-5-5 is not calibrated", out)

    def test_the_judges_a_set_calibrated_are_read_against_the_bad_changes_on_their_lines(self):
        # A Sonnet set grades F1 and F3 with a model judge: it catches bad-free-1 and misses bad-free-3.
        self.side("abc1234", caught=lambda model, seam, change, n: not (
            model == "sonnet" and seam == "triage_ticket" and n == 1 and change == "bad-free-3"))
        self.side("without", caught=lambda model, seam, change, n: False)
        self.floor("abc1234", "sonnet", "triage_ticket", 1, judged=("F1", "F3"))
        self.floor("without", "haiku", "triage_ticket", 1, judged=("F2",))
        self.calibrated()
        self.calibrated(writer="haiku")
        _, out = self.run_cli()
        self.assertIn("abc1234/sonnet/triage_ticket-1: its model judges grade F1, F3; "
                      "on their bad changes 1 caught, 1 missed", out)
        self.assertIn("Bad changes on lines a set's model judge grades: plugin, sonnet 1 caught, 1 missed; "
                      "without, haiku 0 caught, 1 missed", out)

    def test_a_group_with_a_session_not_scored_does_not_hold(self):
        self.side("abc1234")
        self.side("without")
        (self.runs / "without" / "haiku" / "extract_invoice-2" / "scores" / "bad-free-3" / "run-2.json").unlink()
        code, out = self.run_cli()
        self.assertIn("not scored: without/haiku/extract_invoice-2", out)
        self.assertIn("extract_invoice, haiku does not hold: not every session is scored: "
                      "without/haiku/extract_invoice-2", out)
        self.assertIn("extract_invoice, sonnet holds", out)
        self.assertEqual(code, 1)

if __name__ == "__main__":
    unittest.main()
