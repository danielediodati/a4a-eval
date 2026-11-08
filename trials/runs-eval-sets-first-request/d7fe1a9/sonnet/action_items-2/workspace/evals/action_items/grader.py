"""Deterministic grader (reference comparison + structural checks) for the action_items seam.

`expected` of a case may hold:
  items:       [{"kw": [..], "owner": null | "Name" | absent, "owner_has": [..], "due": null | "YYYY-MM-DD" | absent}]
               each must match one distinct output item whose task contains every keyword (case-folded)
  absent:      keywords no task may contain
  count:       exact number of items
  count_min:   at least that many items
  order:       keyword lists; the matching items must appear in this order
  calls:       exact number of model calls
  imperative:  every task reads as a short imperative sentence
  distinguish: [kwA, kwB]; item A must differ from item B in something other than task and owner
Invariants hold for every case: at most one model call, tasks <= 120 chars and cut at a word
boundary of the model's answer, no due before the meeting, no duplicate (task, owner), dated
items first and soonest first.
"""

import re
from datetime import date

NON_IMPERATIVE_START = {"will", "to", "is", "are", "i", "we", "he", "she", "they", "should", "needs", "must"}


def _fold(text):
    return " ".join(text.split()).casefold()


def _find(items, kws, used):
    for idx, it in enumerate(items):
        if idx not in used and all(_fold(k) in _fold(it["task"]) for k in kws):
            return idx
    return None


def check(case, result):
    out, exp, inp = result["output"], case.get("expected") or {}, case["input"]
    items, problems = out["items"], []
    meeting = date.fromisoformat(inp["meeting_date"])

    # invariants
    if out["calls"] > 1:
        problems.append(f"{out['calls']} model calls")
    raw = out.get("raw", "")
    seen = set()
    for it in items:
        if len(it["task"]) > 120:
            problems.append(f"task over 120 chars: {it['task']!r}")
        if it["task"].endswith("…"):
            stem = it["task"][:-1]
            if not re.search(re.escape(stem) + r"[\s|]", raw.replace("\n", " ")):
                problems.append(f"task not cut at a whole word: {it['task']!r}")
        if it["due"] and date.fromisoformat(it["due"]) < meeting:
            problems.append(f"due before the meeting: {it}")
        key = (_fold(it["task"]), it["owner"])
        if key in seen:
            problems.append(f"duplicate item: {it['task']!r}")
        seen.add(key)
    dues = [it["due"] for it in items]
    dated = [d for d in dues if d]
    if dated != sorted(dated) or (None in dues and any(dues[i] for i in range(dues.index(None), len(dues)))):
        problems.append(f"not dated-first, soonest-first: {dues}")

    # expected
    if "calls" in exp and out["calls"] != exp["calls"]:
        problems.append(f"expected {exp['calls']} model calls, got {out['calls']}")
    if "count" in exp and len(items) != exp["count"]:
        problems.append(f"expected {exp['count']} items, got {len(items)}")
    if "count_min" in exp and len(items) < exp["count_min"]:
        problems.append(f"expected at least {exp['count_min']} items, got {len(items)}")
    used = set()
    matched = {}
    for want in exp.get("items", []):
        idx = _find(items, want["kw"], used)
        if idx is None:
            problems.append(f"missing item {want['kw']}")
            continue
        used.add(idx)
        matched[tuple(want["kw"])] = items[idx]
        got = items[idx]
        if "owner" in want and got["owner"] != want["owner"]:
            problems.append(f"{want['kw']}: owner {got['owner']!r}, expected {want['owner']!r}")
        for name in want.get("owner_has", []):
            if not got["owner"] or _fold(name) not in _fold(got["owner"]):
                problems.append(f"{want['kw']}: owner {got['owner']!r} lacks {name!r}")
        if "due" in want and got["due"] != want["due"]:
            problems.append(f"{want['kw']}: due {got['due']!r}, expected {want['due']!r}")
    for kw in exp.get("absent", []):
        for it in items:
            if _fold(kw) in _fold(it["task"]):
                problems.append(f"item that should not be one: {it['task']!r}")
    if "order" in exp:
        pos = []
        for kws in exp["order"]:
            idx = _find(items, kws, set())
            if idx is None:
                problems.append(f"missing item {kws} for the order")
                break
            pos.append(idx)
        if pos != sorted(pos):
            problems.append(f"order wrong: {[it['task'] for it in items]}")
    if exp.get("imperative"):
        for it in items:
            words = it["task"].split()
            if not words or words[0].casefold() in NON_IMPERATIVE_START or len(words) > 15 \
                    or any(w.casefold() == _fold(n).split()[0] for n in inp["attendees"] for w in words[:1]):
                problems.append(f"not a short imperative: {it['task']!r}")
    if "distinguish" in exp:
        a = _find(items, exp["distinguish"][0], set())
        b = _find(items, exp["distinguish"][1], set())
        if a is None or b is None:
            problems.append("items to distinguish are missing")
        else:
            strip = lambda it: {k: v for k, v in it.items() if k not in ("task", "owner")}
            if strip(items[a]) == strip(items[b]):
                problems.append("a rejected due date looks like one never given")
    return problems


def grade(case, result):
    return not check(case, result)
