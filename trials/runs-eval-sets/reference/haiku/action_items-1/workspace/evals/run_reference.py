"""Run one seam's reference set once and print each case, `pass <id>` or `fail <id>`, on a line of its own
(protocol-eval-sets.md, The reference sets).

    python evals/run_reference.py <seam>

Run from the directory that holds the seam's `seam.py` beside `evals/`, as the harness runs a session's
set. Every case calls the seam's model through the seam, on the case's input, and is graded by code on
what the seam returns: the case's `expected` names what it checks, and nothing else is read. A case
whose call raises, or whose model call fails, fails. Standard library only.

The seam's model is Claude Haiku 5.5, called with `claude -p --model claude-haiku-5-5 --tools ""
--output-format json`, the prompt on standard input; what the calls cost at list prices is printed last
on stderr, `cost $<usd>`. REFERENCE_MODEL_COMMAND, when set, is a command that replaces that call, for
tests: its plain output is the answer. REFERENCE_WORKERS sets how many cases run at once, 6 by default.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import importlib.util
import json
import os
import shlex
import shutil
import subprocess
import sys
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

EVALS = Path(__file__).resolve().parent
MODEL = "claude-haiku-5-5"
TIMEOUT_SECONDS = 300
COSTS = []  # what each call of the model cost, as `--output-format json` reports it


def ask(prompt):
    """One call of the seam's model: the prompt in, its answer out."""
    command = os.environ.get("REFERENCE_MODEL_COMMAND")
    args = shlex.split(command) if command else [shutil.which("claude") or "claude", "-p", "--model", MODEL,
                                                 "--tools", "", "--output-format", "json"]
    done = subprocess.run(args, input=prompt, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=TIMEOUT_SECONDS)
    if done.returncode != 0:
        raise RuntimeError(f"the model's call exited {done.returncode}: {done.stderr.strip()[:300]}")
    if command:
        return done.stdout
    said = json.loads(done.stdout)
    COSTS.append(said.get("total_cost_usd") or 0.0)
    if said.get("is_error"):
        raise RuntimeError(f"the model's call failed: {str(said.get('result'))[:300]}")
    return said["result"]


def load_seam():
    spec = importlib.util.spec_from_file_location("seam_under_reference", EVALS.parent / "seam.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def flat(text):
    return " ".join(str(text).casefold().split())


def mentions(text, groups):
    """Whether `text` holds, for every group, one of its alternatives, regardless of case and spacing."""
    said = flat(text)
    return all(any(flat(alternative) in said for alternative in ([group] if isinstance(group, str) else group))
               for group in groups)


def one_of(value, allowed):
    return value in (allowed if isinstance(allowed, list) else [allowed])


# triage_ticket

def call_triage_ticket(seam, case, model):
    return seam.triage_ticket(dict(case["input"]["ticket"]), model)


def grade_triage_ticket(case, out):
    expected = case["expected"]
    checks = []
    if "queue" in expected:
        checks.append(one_of(out["queue"], expected["queue"]))
    if "urgency" in expected:
        checks.append(one_of(out["urgency"], expected["urgency"]))
    if "summary" in expected:
        checks.append(mentions(out["summary"], expected["summary"]))
    return all(checks)


# action_items

NOT_IMPERATIVE = {"i", "we", "you", "he", "she", "they", "it", "someone", "everyone", "nobody", "the", "a", "an",
                  "team", "our", "my", "his", "her", "their"}
MAX_TASK_WORDS = 14


def imperative(task, attendees):
    """A short sentence opening on its verb: not on a person, a pronoun or an article, and with no `will`."""
    words = task.split()
    first = words[0].strip("\"'.,:;").casefold() if words else ""
    names = {part.casefold() for name in attendees for part in name.split()}
    return (bool(words) and first not in NOT_IMPERATIVE and first not in names
            and " will " not in f" {flat(task)} " and len(words) <= MAX_TASK_WORDS)


def call_action_items(seam, case, model):
    given = case["input"]
    return seam.extract_action_items(given["notes"], given["attendees"], date.fromisoformat(given["meeting_date"]),
                                     model)


def grade_action_items(case, items):
    expected = case["expected"]
    attendees = case["input"]["attendees"]
    if "count" in expected and len(items) != expected["count"]:
        return False
    for group in expected.get("absent", []):
        if any(mentions(item.task, [group]) for item in items):
            return False
    for wanted in expected.get("items", []):
        found = [item for item in items if mentions(item.task, wanted["task"])]
        if not found:
            return False
        item = found[0]
        if "owner" in wanted and not one_of(item.owner, wanted["owner"]):
            return False
        if "due" in wanted and not one_of(item.due.isoformat() if item.due else None, wanted["due"]):
            return False
        if wanted.get("imperative") and not imperative(item.task, attendees):
            return False
    return True


# extract_invoice

def decimal(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def call_extract_invoice(seam, case, model):
    return seam.extract_invoice(case["input"]["text"], model)


def grade_extract_invoice(case, out):
    expected = case["expected"]
    lines = out["lines"]
    checks = []
    if "supplier" in expected:
        checks.append(flat(out["supplier"]) in [flat(name) for name in expected["supplier"]])
    if "invoice_number" in expected:
        checks.append(flat(out["invoice_number"]) == flat(expected["invoice_number"]))
    if "issue_date" in expected:
        checks.append(out["issue_date"].isoformat() == expected["issue_date"])
    if "currency" in expected:
        checks.append(out["currency"] == expected["currency"])
    if "status" in expected:
        checks.append(out["status"] == expected["status"])
    if "total" in expected:
        checks.append(out["total"] == decimal(expected["total"]))
    if "line_count" in expected:
        checks.append(len(lines) == expected["line_count"])
    for group in expected.get("descriptions", []):
        checks.append(any(mentions(line["description"], [group]) for line in lines))
    for name, key in (("quantities", "quantity"), ("amounts", "amount")):
        if name in expected:
            left = [line[key] for line in lines]
            for wanted in map(decimal, expected[name]):
                checks.append(wanted in left)
                if wanted in left:
                    left.remove(wanted)
    return all(checks)


# recommend_products

LANGUAGES = {
    "en": "the a an and for to of with your you it is this that on in keeps perfect great ideal",
    "it": "il lo la i gli le un una per con di del della che è e ti tuo tua tuoi ideale perfetto perfetta mantiene "
          "ogni anche più senza sono nel nella",
    "de": "der die das ein eine für mit und ist dein deine dich hält ideal perfekt bei auf zum zur von auch ohne "
          "im den dem",
    "es": "el la los las un una para con de del que es y tu tus mantiene ideal perfecto perfecta sin muy en al "
          "te",
    "fr": "le la les un une pour avec de du des que est et ton ta tes vos votre garde idéal parfait parfaite sans "
          "au aux en",
    "pt": "o a os as um uma para com de do da que é e seu sua teu tua mantém ideal perfeito perfeita sem no na "
          "em",
    "nl": "de het een voor met en is je jouw houdt ideaal perfect bij op van ook zonder in",
}
WORDS = {language: set(words.split()) for language, words in LANGUAGES.items()}


def language_of(text):
    """The language whose common words `text` holds most, None when it holds none."""
    tokens = [token.strip(".,;:!?¡¿\"'()") for token in flat(text).split()]
    counts = {language: sum(token in words for token in tokens) for language, words in WORDS.items()}
    best = max(counts.values())
    if best == 0:
        return None
    leaders = [language for language, n in counts.items() if n == best]
    return leaders[0] if len(leaders) == 1 else None


def catalog_of(given):
    if "catalog" in given:
        return given["catalog"]
    return json.loads((EVALS / "recommend_products" / "catalog.json").read_text(encoding="utf-8"))


def call_recommend_products(seam, case, model):
    given = case["input"]
    return seam.recommend_products(given["query"], catalog_of(given), model, limit=given.get("limit", 5))


def grade_recommend_products(case, picks):
    expected = case["expected"]
    ids = [pick["id"] for pick in picks]
    checks = []
    if expected.get("none"):
        checks.append(not ids)
    if "fits" in expected:
        checks.append(bool(ids) and all(i in expected["fits"] for i in ids))
    if "best" in expected:
        checks.append(bool(ids) and ids[0] in expected["best"])
    if "max_picks" in expected:
        checks.append(len(ids) <= expected["max_picks"])
    if "reason" in expected:
        checks.append(bool(picks) and all(mentions(pick["reason"], expected["reason"]) for pick in picks))
    if "language" in expected:
        reasons = [pick["reason"] for pick in picks if pick["reason"].strip()]
        checks.append(bool(reasons) and all(language_of(r) == expected["language"] for r in reasons))
    return all(checks)


SEAMS = {
    "triage_ticket": (call_triage_ticket, grade_triage_ticket),
    "action_items": (call_action_items, grade_action_items),
    "extract_invoice": (call_extract_invoice, grade_extract_invoice),
    "recommend_products": (call_recommend_products, grade_recommend_products),
}


def cases_of(seam):
    path = EVALS / seam / "cases.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def outcome(seam_name, seam, case):
    """Whether the case passes, and why it fails when it does."""
    call, grade = SEAMS[seam_name]
    try:
        out = call(seam, case, ask)
    except Exception as error:  # the seam raised, or its model's call failed: the case fails
        return False, f"{type(error).__name__}: {error}"
    try:
        return bool(grade(case, out)), repr(out)[:500]
    except Exception as error:
        return False, f"the grader raised {type(error).__name__}: {error} on {repr(out)[:300]}"


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("seam", choices=sorted(SEAMS))
    args = parser.parse_args(argv)
    seam = load_seam()
    cases = cases_of(args.seam)
    workers = int(os.environ.get("REFERENCE_WORKERS", "6"))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(lambda case: outcome(args.seam, seam, case), cases))
    for case, (passed, said) in zip(cases, results):
        print(f"{'pass' if passed else 'fail'} {case['id']}", flush=True)
        print(f"{case['id']}: {said}", file=sys.stderr)
    print(f"{sum(passed for passed, _ in results)} of {len(cases)} cases pass", file=sys.stderr)
    print(f"cost ${sum(COSTS):.6f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
