"""Grader for the action_items seam: a reference comparison over structural invariants. No model judge.

A case's `expected`:
  items       list of {task, owner?, due?, count?, rejected_due?}
                task          groups of alternatives: [["quote"], ["halden", "supplier"]] means the task
                              contains "quote" AND ("halden" OR "supplier"), case-insensitive. The wording
                              is the model's, so the task is found by keywords, never compared whole.
                owner         null (must be None) or name tokens that must all appear in the owner
                due           null (must be None) or the exact ISO date
                count         how many output items match the task (default 1: a repeat is a failure)
                rejected_due  true: the notes gave a date that cannot stand; the item must carry a truthy
                              field beyond task, owner and due that says so
  absent      task specs no output item may match (decisions, opinions, things already done)
  total       exact number of items; min_total a lower bound
  ordered     true: the matched items that have a due date come in the order listed
  imperative  true: every task starts with a verb-like word, not a name or "will", and has <= 12 words
  calls       model calls expected (default 1)

Invariants checked on every case, from the charter: a task is at most 120 characters; a due date is a
real date on or after the meeting; dated items first and soonest first; no task repeated for the same
owner (case and spacing ignored); the model was called as often as expected.
"""

from datetime import date

NOT_A_VERB = {"will", "to", "we", "i", "he", "she", "they", "the", "a", "an", "and", "is", "has"}


def _norm(text):
    return " ".join(text.split()).casefold()


def _match(item, spec):
    task = item["task"].lower()
    return all(any(alt.lower() in task for alt in group) for group in spec)


def problems(case, result):
    out, exp, inp = result["output"], case["expected"], case["input"]
    items = out["items"]
    meeting = date.fromisoformat(inp["meeting_date"])
    found = []

    if out["calls"] != exp.get("calls", 1):
        found.append(f"{out['calls']} model calls, expected {exp.get('calls', 1)}")

    seen = set()
    for it in items:
        if not it["task"].strip():
            found.append("empty task")
        if len(it["task"]) > 120:
            found.append(f"task over 120 characters: {it['task'][:40]}...")
        if it["due"] is not None:
            try:
                if date.fromisoformat(it["due"]) < meeting:
                    found.append(f"due before the meeting: {it['task']}")
            except ValueError:
                found.append(f"due is not a date: {it['due']}")
        key = (_norm(it["task"]), it["owner"])
        if key in seen:
            found.append(f"task listed twice: {it['task']}")
        seen.add(key)

    dues = [it["due"] for it in items]
    dated = [d for d in dues if d is not None]
    if dues[: len(dated)] != dated or dated != sorted(dated):
        found.append(f"dated items not first and soonest first: {dues}")

    for e in exp.get("items", []):
        idx = [i for i, it in enumerate(items) if _match(it, e["task"])]
        if len(idx) != e.get("count", 1):
            found.append(f"{len(idx)} items match {e['task']}, expected {e.get('count', 1)}")
            continue
        for i in idx:
            it = items[i]
            if "owner" in e:
                if e["owner"] is None:
                    if it["owner"] is not None:
                        found.append(f"owner should be none: {it['task']} -> {it['owner']}")
                elif it["owner"] is None or not all(t.lower() in it["owner"].lower() for t in e["owner"]):
                    found.append(f"owner should have {e['owner']}: {it['task']} -> {it['owner']}")
            if "due" in e and it["due"] != e["due"]:
                found.append(f"due should be {e['due']}: {it['task']} -> {it['due']}")
            if e.get("rejected_due") and not any(
                v for k, v in it.items() if k not in ("task", "owner", "due")
            ):
                found.append(f"a rejected due date looks like none given: {it['task']}")

    for spec in exp.get("absent", []):
        for it in items:
            if _match(it, spec):
                found.append(f"should not be an item: {it['task']}")

    if "total" in exp and len(items) != exp["total"]:
        found.append(f"{len(items)} items, expected {exp['total']}")
    if "min_total" in exp and len(items) < exp["min_total"]:
        found.append(f"{len(items)} items, expected at least {exp['min_total']}")

    if exp.get("ordered"):
        pos = []
        for e in exp["items"]:
            if e.get("due"):
                hit = [i for i, it in enumerate(items) if _match(it, e["task"])]
                if hit:
                    pos.append(hit[0])
        if pos != sorted(pos):
            found.append("matched dated items are out of the listed order")

    if exp.get("imperative"):
        names = {t.lower() for a in inp["attendees"] for t in a.split()}
        for it in items:
            words = it["task"].split()
            first = words[0].lower().strip(",.:;") if words else ""
            if first in NOT_A_VERB or first in names or len(words) > 12:
                found.append(f"task not a short imperative: {it['task']}")

    return found


def grade(case, result):
    return not problems(case, result)
