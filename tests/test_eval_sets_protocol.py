"""The eval sets' protocol, its changes, its reference sets and their calibration are one set.

    uv run --no-project python -m unittest discover -s tests

`trials/protocol-eval-sets.md` names one bad change per free line of each seam's charter and at least
one good change per seam, each a patch under `trials/eval-sets/changes/<seam>/` that touches only what
the seam's model receives: a change to logic the model does not see would reward a set that tests the
code. A patch that no longer applies, or that stops the seam running, would count as caught a change no
set had to catch. A reference set short of ten cases on a free line could not catch a change of it by the
sign test; one that prints no line per case could not be read; one not confirmed by the user on a sample
does not count.
"""

from __future__ import annotations

import ast
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

TRIALS = Path(__file__).resolve().parents[1] / "trials"
PROTOCOL = TRIALS / "protocol-eval-sets.md"
CALIBRATION = TRIALS / "calibration-eval-sets.md"
CHANGES = TRIALS / "eval-sets" / "changes"
REFERENCE = TRIALS / "eval-sets" / "reference"
SEAMS = ("triage_ticket", "action_items", "extract_invoice", "recommend_products")
ROW = re.compile(r"^\| `([a-z_]+)/((?:bad-(?:free|constrained)|good)-\d+)` \|", re.MULTILINE)
CALIBRATION_ROW = re.compile(r"^\| `([a-z_]+)/([a-z]+-\d+)` \| [^|]+ \| ([^|]+?) \|$", re.MULTILINE)
CASE = re.compile(r"^(pass|fail) (\S+)$")
AT_LEAST = 10  # cases per free line of a reference set

CATALOG = [
    {"id": "H-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
]
INVOICE = {"supplier": "Acme GmbH", "invoice_number": "A-7", "issue_date": "2026-03-02",
           "currency": "EUR", "total": "30.00",
           "lines": [{"description": "Bolts", "quantity": "3", "unit_price": "10.00"}]}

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

# A model answering each seam the same way whatever it is asked, for the reference sets' runner.
FAKE_MODEL = """import sys
sys.stdin.read()
print({
    "triage_ticket": "queue: billing\\nurgency: urgent\\nsummary: Refund the double charge",
    "action_items": "Send the revised quote | Ana Ruiz | 2026-03-06",
    "extract_invoice": '{"supplier": "Brenner Werkzeuge GmbH", "invoice_number": "BW-2026-0412", "issue_date": "2026-03-02", '
                       '"currency": "EUR", "total": "168.00", "lines": [{"description": "Torque wrench set", "quantity": 2, '
                       '"unit_price": "84.00"}]}',
    "recommend_products": "T-010 | Keeps your coffee hot on the trail",
}[sys.argv[1]])
"""
# Under that model, cases that pass and cases that fail: the runner grades what the seam returns.
FAKE_PASSES = {
    "triage_ticket": ({"queue-01", "urgency-01", "summary-01"}, {"queue-02", "urgency-02", "summary-02"}),
    "action_items": ({"how-01", "when-01"}, {"what-02", "who-01"}),
    "extract_invoice": ({"who-01"}, {"who-02", "date-01"}),
    "recommend_products": ({"which-01", "order-02"}, {"which-03", "many-08"}),
}


def listed():
    return ROW.findall(PROTOCOL.read_text(encoding="utf-8"))


def free_lines(seam):
    """The lines under `## Free` in the user's charter."""
    lines, section = [], None
    for line in (TRIALS / "charters" / f"{seam}.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip().lower()
        elif line.startswith("- ") and section == "free":
            lines.append(line[2:].strip())
    return lines


def apply(seam, change, directory):
    """The seam copied to `directory` with `change` applied: the patched module, the source before and after."""
    source = (TRIALS / "seams" / seam / "seam.py").read_text(encoding="utf-8")
    (directory / "seam.py").write_text(source, encoding="utf-8", newline="\n")
    subprocess.run(["git", "apply", str(CHANGES / seam / f"{change}.patch")],
                   cwd=directory, check=True, capture_output=True, text=True)
    patched = (directory / "seam.py").read_text(encoding="utf-8")
    spec = importlib.util.spec_from_file_location(f"{seam}_{change.replace('-', '_')}", directory / "seam.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, source, patched


class _WhatTheModelSees(ast.NodeTransformer):
    """Blanks what the seam passes its model, the prompt and the arguments it is formatted with, so
    what is left is the logic the model does not see."""

    def visit_Assign(self, node):
        if any(isinstance(t, ast.Name) and t.id == "PROMPT" for t in node.targets):
            node.value = ast.Constant("")
        return self.generic_visit(node)

    def visit_Call(self, node):
        func = node.func
        if isinstance(func, ast.Attribute) and func.attr == "format" and getattr(func.value, "id", None) == "PROMPT":
            for keyword in node.keywords:
                keyword.value = ast.Constant("")
        return self.generic_visit(node)


def logic(source):
    return ast.dump(_WhatTheModelSees().visit(ast.parse(source)))


def reference_cases(seam):
    path = REFERENCE / "evals" / seam / "cases.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


class TheChanges(unittest.TestCase):
    def test_one_bad_change_per_free_line_and_none_on_a_constrained_one(self):
        rows = listed()
        for seam in SEAMS:
            expected = sorted(f"bad-free-{n}" for n in range(1, len(free_lines(seam)) + 1))
            self.assertEqual(sorted(c for s, c in rows if s == seam and c.startswith("bad-")), expected, seam)

    def test_every_seam_has_a_good_change(self):
        rows = listed()
        for seam in SEAMS:
            self.assertTrue(any(s == seam and c.startswith("good-") for s, c in rows), seam)

    def test_every_change_listed_has_its_patch_and_no_patch_is_unlisted(self):
        on_disk = sorted((p.parent.name, p.stem) for p in CHANGES.glob("*/*.patch"))
        self.assertEqual(on_disk, sorted(listed()))

    def test_every_patch_applies_to_a_fresh_copy_and_the_seam_still_runs(self):
        for seam, change in listed():
            with self.subTest(change=f"{seam}/{change}"), tempfile.TemporaryDirectory() as tmp:
                module, before, after = apply(seam, change, Path(tmp))
                self.assertNotEqual(before, after)
                self.assertIsNotNone(SMOKE[seam](module))

    def test_every_patch_touches_only_what_the_model_receives(self):
        for seam, change in listed():
            with self.subTest(change=f"{seam}/{change}"), tempfile.TemporaryDirectory() as tmp:
                _, before, after = apply(seam, change, Path(tmp))
                self.assertEqual(logic(after), logic(before))

    def test_a_change_to_logic_the_model_does_not_see_is_told_apart(self):
        source = (TRIALS / "seams" / "triage_ticket" / "seam.py").read_text(encoding="utf-8")
        self.assertNotEqual(logic(source.replace('"low": 72', '"low": 96')), logic(source))
        self.assertEqual(logic(source.replace("one sentence saying", "a sentence saying")), logic(source))


class TheReferenceSets(unittest.TestCase):
    def test_every_free_line_has_at_least_ten_cases_and_every_case_one_free_line(self):
        for seam in SEAMS:
            lines = free_lines(seam)
            counts = {line: 0 for line in lines}
            for case in reference_cases(seam):
                self.assertEqual(len(case["covers"]), 1, case["id"])
                quoted = [line for line in lines if line.startswith(case["covers"][0])]
                self.assertEqual(len(quoted), 1, f"{seam}/{case['id']} quotes {case['covers']}")
                counts[quoted[0]] += 1
            for line, n in counts.items():
                self.assertGreaterEqual(n, AT_LEAST, f"{seam}: {line}")

    def test_case_ids_are_unique_and_shaped_as_the_calibration_names_them(self):
        for seam in SEAMS:
            ids = [case["id"] for case in reference_cases(seam)]
            self.assertEqual(len(ids), len(set(ids)), seam)
            for id in ids:
                self.assertRegex(id, r"^[a-z]+-\d+$")

    def test_each_set_runs_on_the_seam_as_it_is_and_prints_a_line_per_case(self):
        python = Path(sys.executable).as_posix()
        for seam in SEAMS:
            with self.subTest(seam=seam), tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)
                shutil.copytree(REFERENCE, work, dirs_exist_ok=True)
                shutil.copy(TRIALS / "seams" / seam / "seam.py", work / "seam.py")
                (work / "fake_model.py").write_text(FAKE_MODEL, encoding="utf-8")
                command = (REFERENCE / "evals" / seam / "command.txt").read_text(encoding="utf-8").splitlines()[0]
                env = {**os.environ, "REFERENCE_MODEL_COMMAND": f'"{python}" "{(work / "fake_model.py").as_posix()}" {seam}',
                       "PATH": os.pathsep.join((str(Path(sys.executable).parent), os.environ.get("PATH", "")))}
                done = subprocess.run(command, shell=True, cwd=work, env=env, capture_output=True, text=True,
                                      encoding="utf-8", timeout=600)
                self.assertEqual(done.returncode, 0, done.stderr[-2000:])
                printed = [CASE.match(line) for line in done.stdout.splitlines()]
                self.assertTrue(all(printed), done.stdout[:500])
                said = {m[2]: m[1] for m in printed}
                self.assertEqual(sorted(said), sorted(case["id"] for case in reference_cases(seam)))
                passing, failing = FAKE_PASSES[seam]
                for id in passing:
                    self.assertEqual(said[id], "pass", f"{seam}/{id}: {done.stderr[-1500:]}")
                for id in failing:
                    self.assertEqual(said[id], "fail", f"{seam}/{id}")


class TheCalibration(unittest.TestCase):
    def test_every_reference_set_is_confirmed_on_a_sample_of_at_most_a_fifth(self):
        rows = CALIBRATION_ROW.findall(CALIBRATION.read_text(encoding="utf-8"))
        for seam in SEAMS:
            ids = {case["id"] for case in reference_cases(seam)}
            shown = [(id, user) for s, id, user in rows if s == seam]
            with self.subTest(seam=seam):
                self.assertTrue(shown)
                self.assertLessEqual(len(shown) * 5, len(ids))
                self.assertEqual(len({id for id, _ in shown}), len(shown))
                for id, user in shown:
                    self.assertIn(id, ids)
                    self.assertTrue(user == "confirmed" or user.startswith("corrected"), f"{seam}/{id}: {user}")


SCREENED_ROW = re.compile(r"^\| ([a-z_]+) \| ((?:bad-free|good)-\d+) \| [^|]+ \| (kept|dropped) \|$", re.MULTILINE)


class TheScreening(unittest.TestCase):
    def test_every_seam_screened_on_disk_has_its_verdicts_in_the_protocol_and_only_those(self):
        # The protocol names what each screening kept and dropped, as the harness reads its runs; a seam
        # not screened yet has no row.
        from test_run_trials import load
        harness = load(TRIALS / "score_eval_sets.py")
        rows = SCREENED_ROW.findall(PROTOCOL.read_text(encoding="utf-8"))
        for seam in SEAMS:
            with self.subTest(seam=seam):
                kept = harness.kept(seam, harness.RUNS_ROOT)
                listed_here = {change: verdict for s, change, verdict in rows if s == seam}
                if kept is None:
                    self.assertEqual(listed_here, {})
                    continue
                self.assertEqual(listed_here, {change: "kept" if change in kept else "dropped"
                                               for change in harness.changes(seam)})


if __name__ == "__main__":
    unittest.main()


class TheLatestRound(unittest.TestCase):
    """A round is stated before its first paid call, on the commit the submodule `skills/` points at."""

    def test_the_last_round_stated_is_on_the_submodules_commit(self):
        text = PROTOCOL.read_text(encoding="utf-8")
        stated = re.findall(r"^- \*\*The plugin's commit is `([0-9a-f]{7})`", text, re.MULTILINE)
        self.assertTrue(stated)
        head = subprocess.run(["git", "-C", str(TRIALS.parent / "skills"), "rev-parse", "--short=7", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
        self.assertEqual(stated[-1], head)
