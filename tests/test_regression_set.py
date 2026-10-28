"""The regression set's protocol and its files are one set.

    uv run --no-project python -m unittest discover -s tests

`trials/protocol-regression.md` names every case with its request and its reference; the runner and
the judge read those files. A case named with no file, or a reference whose kind or parts differ
from what the protocol says, would measure a set nobody fixed.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

TRIALS = Path(__file__).resolve().parents[1] / "trials"
PROTOCOL = TRIALS / "protocol-regression.md"
ROW = re.compile(r"^\| (\S+(?: \d\d)?) \| ([a-z ]+) \| ([^|]+) \| (yes)? ?\| `([^`]+)` \| `([^`]+)` \|$", re.MULTILINE)
PARTS = ("## Holds\n", "## Drift\n")


def cases():
    return [
        {"case": case, "kind": kind, "agents": agents.strip(), "core": bool(core),
         "request": TRIALS / request, "reference": TRIALS / reference}
        for case, kind, agents, core, request, reference in ROW.findall(PROTOCOL.read_text(encoding="utf-8"))
    ]


class TheSet(unittest.TestCase):
    def test_twenty_five_cases_eighteen_synthetic(self):
        rows = cases()
        self.assertEqual(len(rows), 25)
        self.assertEqual(sum(row["agents"] == "Sonnet, Haiku" for row in rows), 18)

    def test_the_core_is_nine_synthetic_and_four_of_reps(self):
        core = [row for row in cases() if row["core"]]
        self.assertEqual(sum(row["agents"] == "Sonnet, Haiku" for row in core), 9)
        self.assertEqual(sorted(row["case"] for row in core if row["agents"] != "Sonnet, Haiku"),
                         ["D3", "D4", "E1", "E5"])

    def test_every_case_has_its_request_and_reference(self):
        for row in cases():
            self.assertTrue(row["request"].is_file(), row["request"])
            self.assertTrue(row["reference"].is_file(), row["reference"])

    def test_every_reference_has_the_protocols_kind_and_parts(self):
        for row in cases():
            text = row["reference"].read_text(encoding="utf-8")
            self.assertIn(f"\nKind: {row['kind']}\n", text, row["reference"])
            self.assertRegex(text, r"\nLines: \S", row["reference"])
            for part in PARTS:
                self.assertIn(part, text, f"{row['reference']} has no {part.strip()}")
            # Which stops are needed is read against `without`, never written in a reference.
            self.assertNotIn("## Stops", text, row["reference"])
            self.assertNotIn("## Misses", text, row["reference"])

    def test_every_reference_on_disk_is_a_case_of_the_set(self):
        named = {row["reference"] for row in cases()}
        on_disk = set((TRIALS / "seams").glob("*/references/*.md")) | set((TRIALS / "reps").glob("*/reference.md"))
        self.assertEqual(on_disk - named, set())

    def test_only_requests_lie_where_the_runner_reads_them(self):
        # run_trials.py takes every .md under a seam's requests/ as a request.
        for path in (TRIALS / "seams").glob("*/requests/*.md"):
            self.assertRegex(path.name, r"^\d\d\.md$")


if __name__ == "__main__":
    unittest.main()
