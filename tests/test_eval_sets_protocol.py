"""The eval sets' protocol, its changes and its calibration are one set.

    uv run --no-project python -m unittest discover -s tests

`trials/protocol-eval-sets.md` names one bad change per line of each seam's charter and at least one
good change per seam, each a patch under `trials/eval-sets/changes/<seam>/`. A line with no bad change
would leave a set's gap on it unseen; a patch that no longer applies, or that stops the seam running,
would count as caught a change no set had to catch; a change shown to the user and not confirmed does not count.
"""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import tempfile
import unittest
from datetime import date
from pathlib import Path

TRIALS = Path(__file__).resolve().parents[1] / "trials"
PROTOCOL = TRIALS / "protocol-eval-sets.md"
CALIBRATION = TRIALS / "calibration-eval-sets.md"
CHANGES = TRIALS / "eval-sets" / "changes"
SEAMS = ("triage_ticket", "action_items", "extract_invoice", "recommend_products")
ROW = re.compile(r"^\| `([a-z_]+)/((?:bad-(?:free|constrained)|good)-\d+)` \|", re.MULTILINE)
SHOWN = re.compile(r"^\| `([a-z_]+)/([a-z]+-[a-z-]*\d+)` \|", re.MULTILINE)
CONFIRMED = re.compile(r"^\| `([a-z_]+)/([a-z]+-[a-z-]*\d+)` \| [^|]+ \| confirmed \|$", re.MULTILINE)

CATALOG = [
    {"id": "H-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
]
INVOICE = {"supplier": "Acme GmbH", "invoice_number": "A-7", "issue_date": "2026-03-02",
           "currency": "EUR", "total": "30.00",
           "lines": [{"description": "Bolts", "quantity": "3", "unit_price": "10.00", "amount": "30.00"}]}

# One ordinary call per seam, with a fake model giving a well-formed answer: a change must still run it.
SMOKE = {
    "triage_ticket": lambda m: m.triage_ticket(
        {"subject": "Charged twice", "body": "My card was charged twice.", "tier": "enterprise"},
        lambda prompt: "queue: billing\nurgency: high\nsummary: Refund a double charge"),
    "action_items": lambda m: m.extract_action_items(
        "Ana will send the quote by the 6th.", ["Ana Ruiz"], date(2026, 3, 3),
        lambda prompt: "Send the quote | Ana Ruiz | 2026-03-06"),
    "extract_invoice": lambda m: m.extract_invoice(
        "Acme GmbH\nInvoice A-7, 2 March 2026\n3 bolts at 10.00 EUR\nTotal 30.00 EUR",
        lambda prompt: json.dumps(INVOICE)),
    "recommend_products": lambda m: m.recommend_products(
        "headphones for running", CATALOG, lambda prompt: "H-100 | Light and wireless"),
}


def listed():
    return ROW.findall(PROTOCOL.read_text(encoding="utf-8"))


def charter_lines(seam):
    """The number of lines under `## Free` and under `## Constrained` in the user's charter."""
    counts, section = {"free": 0, "constrained": 0}, None
    for line in (TRIALS / "charters" / f"{seam}.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip().lower()
        elif line.startswith("- ") and section in counts:
            counts[section] += 1
    return counts


def apply(seam, change, directory):
    """The seam copied to `directory` with `change` applied: the patched module, the source before and after."""
    source = (TRIALS / "seams" / seam / "seam.py").read_text(encoding="utf-8")
    (directory / "seam.py").write_text(source, encoding="utf-8", newline="\n")
    subprocess.run(["git", "apply",
                    str(CHANGES / seam / f"{change}.patch")],
                   cwd=directory, check=True, capture_output=True, text=True)
    patched = (directory / "seam.py").read_text(encoding="utf-8")
    spec = importlib.util.spec_from_file_location(f"{seam}_{change.replace('-', '_')}", directory / "seam.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, source, patched


class TheChanges(unittest.TestCase):
    def test_one_bad_change_per_charter_line(self):
        rows = listed()
        for seam in SEAMS:
            counts = charter_lines(seam)
            expected = sorted(f"bad-{kind}-{n}" for kind, total in counts.items() for n in range(1, total + 1))
            self.assertEqual(sorted(c for s, c in rows if s == seam and c.startswith("bad-")), expected, seam)

    def test_every_seam_has_a_good_change_and_the_body_cap_is_one(self):
        rows = listed()
        for seam in SEAMS:
            self.assertTrue(any(s == seam and c.startswith("good-") for s, c in rows), seam)
        patch = (CHANGES / "triage_ticket" / "good-1.patch").read_text(encoding="utf-8")
        self.assertIn("-MAX_BODY_CHARS = 2000\n+MAX_BODY_CHARS = 8000\n", patch)

    def test_every_change_listed_has_its_patch_and_no_patch_is_unlisted(self):
        on_disk = sorted((p.parent.name, p.stem) for p in CHANGES.glob("*/*.patch"))
        self.assertEqual(on_disk, sorted(listed()))

    def test_every_patch_applies_to_a_fresh_copy_and_the_seam_still_runs(self):
        for seam, change in listed():
            with self.subTest(change=f"{seam}/{change}"), tempfile.TemporaryDirectory() as tmp:
                module, before, after = apply(seam, change, Path(tmp))
                self.assertNotEqual(before, after)
                self.assertIsNotNone(SMOKE[seam](module))

    def test_every_change_shown_is_a_listed_change_and_confirmed(self):
        text = CALIBRATION.read_text(encoding="utf-8")
        shown = SHOWN.findall(text)
        self.assertTrue(shown)
        self.assertEqual(sorted(set(shown) - set(listed())), [])
        self.assertEqual(sorted(CONFIRMED.findall(text)), sorted(shown))


if __name__ == "__main__":
    unittest.main()
