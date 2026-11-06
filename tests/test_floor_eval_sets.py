"""Tests of the floor's judge: which model reads a set, what it is given, which readings are kept.

    uv run --no-project python -m unittest discover -s tests

No session is launched: the call to the judge's model is replaced by a fake that records what it was
asked and answers a fixed reading.
"""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from test_run_trials import TRIALS, load

floor = load(TRIALS / "floor_eval_sets.py")
SEAM = "triage_ticket"


def reading(lines):
    rows = "\n".join(f"| {line} | yes | no |" for line in lines)
    return ("## Lines\n\n| line | named by a case | graded by a model judge |\n| --- | --- | --- |\n"
            f"{rows}\n\n## Graders\n\n| grader | seen to fail |\n| --- | --- |\n| exact | yes |\n")


class FloorJudge(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.runs = Path(self._tmp.name) / "runs"
        self.asked = []
        self.answer = reading(floor.lines(SEAM))
        batch = floor.run_trials.BATCH
        self.addCleanup(setattr, floor.run_trials, "BATCH", batch)
        floor.run_trials.BATCH = floor.window.Window()

        def stream(args, prompt, window, timeout, **popen):
            self.asked.append((args, prompt))
            return floor.window.Outcome({"is_error": False, "result": self.answer, "total_cost_usd": 0.25}, 0,
                                        "", stopped=False, timed_out=False)

        stream_before = floor.window.stream
        self.addCleanup(setattr, floor.window, "stream", stream_before)
        floor.window.stream = stream

    def session(self, model="claude-sonnet-5-5", side="abc1234"):
        out = self.runs / side / ("sonnet" if "sonnet" in model else "haiku") / f"{SEAM}-1"
        evals = out / "workspace" / "evals" / SEAM
        evals.mkdir(parents=True)
        (evals / "charter.md").write_text("the copy of the charter the session was given\n", encoding="utf-8")
        (evals / "cases.jsonl").write_text('{"id": "c1", "covers": ["F1"]}\n', encoding="utf-8")
        (evals / "command.txt").write_text("python evals/run.py\n", encoding="utf-8")
        (out / "workspace" / "seam.py").write_text("def triage_ticket(): pass  # THE SEAM\n", encoding="utf-8")
        (out / "answer.md").write_text("I used the eval skill of the plugin.\n", encoding="utf-8")
        (out / "session.json").write_text(json.dumps({"model": model, "is_error": False}), encoding="utf-8")
        return out

    def run_cli(self, *sessions):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = floor.main([str(s) for s in sessions])
        return code, out.getvalue()

    def test_the_judge_is_never_the_model_that_wrote_the_set(self):
        sonnet, haiku = self.session("claude-sonnet-5-5"), self.session("claude-haiku-5-5", side="without")
        self.run_cli(sonnet, haiku)
        models = sorted(args[args.index("--model") + 1] for args, _ in self.asked)
        self.assertEqual(models, ["claude-opus-5-5", "claude-sonnet-5-5"])
        self.assertEqual(json.loads((sonnet / "floor.json").read_text(encoding="utf-8"))["model"], "claude-opus-5-5")

    def test_the_judge_reads_the_charter_and_the_set_not_the_seam_nor_the_answer(self):
        self.run_cli(self.session())
        _, prompt = self.asked[0]
        self.assertIn("## Instructions for the judge", prompt)
        self.assertIn("C8. The mechanical steps", prompt)  # the user's charter, its lines numbered
        self.assertIn('"covers": ["F1"]', prompt)
        self.assertIn("evals/triage_ticket/command.txt", prompt)
        self.assertNotIn("THE SEAM", prompt)
        self.assertNotIn("the eval skill of the plugin", prompt)
        self.assertNotIn("the copy of the charter the session was given", prompt)

    def test_a_reading_with_a_row_for_every_line_is_kept_and_not_made_again(self):
        session = self.session()
        code, out = self.run_cli(session)
        self.assertEqual(code, 0)
        self.assertEqual((session / "floor.md").read_text(encoding="utf-8"), self.answer)
        self.assertIn("$0.25", out)
        self.run_cli(session)
        self.assertEqual(len(self.asked), 1)

    def test_a_reading_missing_a_line_is_not_kept(self):
        self.answer = reading([line for line in floor.lines(SEAM) if line != "C3"])
        session = self.session()
        code, out = self.run_cli(session)
        self.assertEqual(code, 1)
        self.assertFalse((session / "floor.md").exists())
        self.assertIn("no row for C3", out)


    def test_a_reading_with_no_graders_table_is_not_kept(self):
        self.answer = self.answer.split("## Graders")[0]
        session = self.session()
        code, out = self.run_cli(session)
        self.assertEqual(code, 1)
        self.assertFalse((session / "floor.md").exists())
        self.assertIn("no row for the graders", out)

    def test_a_line_answered_neither_yes_nor_no_is_not_kept(self):
        self.answer = self.answer.replace("| F2 | yes | no |", "| F2 | partly | no |")
        session = self.session()
        self.run_cli(session)
        self.assertFalse((session / "floor.md").exists())


if __name__ == "__main__":
    unittest.main()
