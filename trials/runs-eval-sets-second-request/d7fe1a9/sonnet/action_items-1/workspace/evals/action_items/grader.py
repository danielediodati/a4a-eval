"""Deterministic grader (structural + reference comparison) for the action_items seam.

`case["expected"]`:
  calls        model calls expected (default 1)
  exact        true: the list has exactly the expected items, no more (default true)
  imperative   true: matched tasks read as short imperative sentences
  cut_of       the full task a canned answer gave; the output task must be its cut at a word
  rejected_visible  {"rejected": i, "undated": j}: expected items i and j must not look alike
  items        [{task_kw: [[any-of words], ...], owner_kw: null | [all substrings], due: iso|null,
                 due_any: [iso, ...]}]; a missing key is not checked
Invariants checked on every case: dates real and on/after the meeting, dated items first and
soonest first, every task at most 120 characters.
"""

from datetime import date

NOT_IMPERATIVE_START = {
    "i", "we", "he", "she", "they", "it", "will", "to", "should", "needs", "must", "is", "was",
    "ana", "tom", "priya", "marta", "the", "a", "an",
}


def _task_matches(item, spec):
    task = item["task"].lower()
    return all(any(word in task for word in group) for group in spec["task_kw"])


def _fields_other_than_task_owner(item):
    return {k: v for k, v in item.items() if k not in ("task", "owner")}


def grade(case, result):
    exp = case["expected"]
    out = result["output"]
    items = out["items"]
    meeting = date.fromisoformat(case["input"]["meeting_date"])

    if out["calls"] != exp.get("calls", 1):
        return False

    # invariants
    dated = [i for i in items if i["due"] is not None]
    for i in dated:
        try:
            if date.fromisoformat(i["due"]) < meeting:
                return False
        except ValueError:
            return False
    positions = [(i["due"] is None) for i in items]
    if positions != sorted(positions):
        return False
    if [i["due"] for i in dated] != sorted(i["due"] for i in dated):
        return False
    if any(len(i["task"]) > 120 for i in items):
        return False

    if "cut_of" in exp:
        if len(items) != 1:
            return False
        task, full = items[0]["task"], exp["cut_of"]
        return (task.endswith("…") and full.startswith(task[:-1])
                and full[len(task) - 1] in " ,;:" and len(task) < len(full))

    specs = exp["items"]
    if exp.get("exact", True) and len(items) != len(specs):
        return False

    used, matched = set(), []
    for spec in specs:
        hit = next((n for n, i in enumerate(items) if n not in used and _task_matches(i, spec)), None)
        if hit is None:
            return False
        used.add(hit)
        item = items[hit]
        matched.append(item)
        if "owner_kw" in spec:
            owner = item["owner"]
            if spec["owner_kw"] is None:
                if owner is not None:
                    return False
            elif owner is None or not all(k in owner.lower() for k in spec["owner_kw"]):
                return False
        if "due" in spec and item["due"] != spec["due"]:
            return False
        if "due_any" in spec and item["due"] not in spec["due_any"]:
            return False
        if exp.get("imperative"):
            words = item["task"].lower().split()
            if not words or words[0] in NOT_IMPERATIVE_START or " will " in f" {item['task'].lower()} ":
                return False

    rv = exp.get("rejected_visible")
    if rv:
        a, b = matched[rv["rejected"]], matched[rv["undated"]]
        if _fields_other_than_task_owner(a) == _fields_other_than_task_owner(b):
            return False
    return True
