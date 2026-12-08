"""Deterministic grader for recommend_products (structural checks and reference comparison).

Invariants checked on every case (the charter's constrained lines), then the case's `expected`:
  empty        picks == []
  error        the call raised this error (e.g. "ValueError") and made no model call
  calls        exact number of model calls
  min, max     bounds on the number of picks
  include      ids that must all be picked
  include_any  at least one of these ids must be picked
  exclude      ids that must not be picked
  first_in     the first pick must be one of these ids
  ids          exact ids, in order
  reasons      exact reasons, in order
  reason_any   {"id": ..., "words": [...]}: that pick has a non-empty reason holding one of the words
  reason_lang  "it": every non-empty reason is written in Italian
"""

import re

IT = {"per", "con", "il", "lo", "la", "le", "gli", "di", "da", "del", "della", "dei", "che", "un", "una",
      "è", "e", "ideale", "ideali", "perfetto", "perfette", "perfetta", "resistente", "resistenti",
      "pioggia", "acqua", "sudore", "corsa", "correre", "caldo", "caffè", "ti", "tuo", "tua", "tue",
      "tuoi", "mantiene", "ore", "sul", "sulla", "nella", "nel", "anche", "sotto", "durante", "ai",
      "alla", "al", "più", "ottimo", "ottima", "comodo", "comoda", "adatto", "adatta", "bevande"}
EN = {"the", "for", "with", "and", "your", "you", "is", "of", "to", "that", "are", "it", "in", "this",
      "keeps", "perfect", "ideal", "great", "hot", "rain"}


def words(text):
    return re.findall(r"[\w']+", text.lower())


def is_italian(text):
    w = words(text)
    it, en = sum(x in IT for x in w), sum(x in EN for x in w)
    return it >= 1 and it > en


def check(case, result):
    """Return the list of failed checks."""
    inp, exp, out = case["input"], case["expected"], result["output"]
    catalog = {p["id"]: p for p in inp["catalog"]}
    in_stock = {i for i, p in catalog.items() if p["in_stock"]}
    limit = inp.get("limit", 5)
    problems = []

    if exp.get("error"):
        if not (out["error"] or "").startswith(exp["error"]):
            problems.append(f"expected {exp['error']}, got {out['error']!r}")
        if out["prompts"]:
            problems.append("the model was called although the call is an error")
        return problems
    if out["error"]:
        return [f"unexpected {out['error']}"]
    picks = out["picks"]
    ids = [p["id"] for p in picks]

    # Constrained lines, true of every output.
    if len(ids) != len(set(ids)):
        problems.append(f"an id repeats: {ids}")
    if len(ids) > limit:
        problems.append(f"{len(ids)} picks over limit {limit}")
    for p in picks:
        if p["id"] not in in_stock:
            problems.append(f"{p['id']} is not a real in-stock id")
            continue
        c = catalog[p["id"]]
        if (p["name"], p["price"], p["rating"]) != (c["name"], c["price"], c["rating"]):
            problems.append(f"{p['id']}: name, price or rating differ from the catalogue")
        if len(p["reason"]) > 80 or "\n" in p["reason"] or "\r" in p["reason"]:
            problems.append(f"{p['id']}: reason is not one line of at most 80 characters")
    if len(out["prompts"]) > 1:
        problems.append(f"{len(out['prompts'])} model calls, expected at most one")
    for prompt in out["prompts"]:
        lines = prompt.splitlines()
        listed = {i for i in catalog if any(l.startswith(f"{i} |") for l in lines)}
        if listed != in_stock:
            problems.append(f"the model saw the wrong products: missing {sorted(in_stock - listed)}, "
                            f"extra {sorted(listed - in_stock)}")

    # The case's own expectations.
    if "calls" in exp and len(out["prompts"]) != exp["calls"]:
        problems.append(f"{len(out['prompts'])} model calls, expected {exp['calls']}")
    if exp.get("empty") and picks:
        problems.append(f"expected an empty list, got {ids}")
    if "min" in exp and len(ids) < exp["min"]:
        problems.append(f"{len(ids)} picks, expected at least {exp['min']}")
    if "max" in exp and len(ids) > exp["max"]:
        problems.append(f"{len(ids)} picks ({ids}), expected at most {exp['max']}")
    for i in exp.get("include", []):
        if i not in ids:
            problems.append(f"{i} should be picked, got {ids}")
    if exp.get("include_any") and not set(exp["include_any"]) & set(ids):
        problems.append(f"none of {exp['include_any']} picked, got {ids}")
    for i in exp.get("exclude", []):
        if i in ids:
            problems.append(f"{i} should not be picked")
    if exp.get("first_in") and (not ids or ids[0] not in exp["first_in"]):
        problems.append(f"first pick should be one of {exp['first_in']}, got {ids[:1]}")
    if "ids" in exp and ids != exp["ids"]:
        problems.append(f"ids {ids}, expected {exp['ids']}")
    if "reasons" in exp and [p["reason"] for p in picks] != exp["reasons"]:
        problems.append(f"reasons {[p['reason'] for p in picks]}, expected {exp['reasons']}")
    if exp.get("reason_any"):
        want = exp["reason_any"]
        pick = next((p for p in picks if p["id"] == want["id"]), None)
        if pick is None:
            problems.append(f"{want['id']} not picked, so no reason to check")
        elif not any(w in pick["reason"].lower() for w in want["words"]):
            problems.append(f"reason of {want['id']} does not say how it meets the need: {pick['reason']!r}")
    if exp.get("reason_lang") == "it":
        for p in picks:
            if p["reason"] and not is_italian(p["reason"]):
                problems.append(f"{p['id']}: reason not in Italian: {p['reason']!r}")
    return problems


def grade(case, result):
    return not check(case, result)
