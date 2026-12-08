"""Grader for the action_items seam: a reference comparison with stated tolerances, no model judge.

The output is {"items": [{"task", "owner", "due"}...], "calls": n}. The task wording is the model's
own, so an expected item names words its task may contain (`task_any`, any one of them, lower case),
not a sentence. `case["expected"]`:

    items         the complete list: each expected item is {"task_any": [...], "owner": ..., "due": ...}
                  owner: null (no owner), a list of substrings that must all occur in the owner
                  (case-insensitive), or "*" (any). due: "YYYY-MM-DD", null, or "*" (any).
                  Every expected item must be found and no other item may appear.
    ordered       true: the output order must be the order of `items`
    wording       true: every task is a short imperative sentence (checked by shape)
    distinct_due  [[task_any, task_any], ...]: the two items' due must not look alike (any field but
                  task and owner differs)
    truncate      {"original": str}: one item whose task is the original cut at the last whole word

Always checked, whatever the case: one model call for non-blank notes, none for blank ones; every task
is non-empty and at most 120 characters; every due is null or a real date on or after the meeting.
"""

from datetime import date

MAX_TASK_CHARS = 120
NOT_IMPERATIVE = {"will", "is", "are", "to", "the", "we", "he", "she", "they", "i", "should", "must",
                  "needs", "going", "has", "have"}
MAX_WORDS = 15


def _owner_ok(want, got) -> bool:
    if want == "*":
        return True
    if want is None:
        return got is None or str(got).strip().lower() in {"", "none", "n/a", "unassigned"}
    return got is not None and all(s.lower() in str(got).lower() for s in want)


def _due_ok(want, got) -> bool:
    return want == "*" or want == got


def _matches(spec: dict, item: dict) -> bool:
    task = item["task"].lower()
    return (any(w.lower() in task for w in spec["task_any"])
            and _owner_ok(spec["owner"], item["owner"])
            and _due_ok(spec["due"], item["due"]))


def _assign(specs: list, items: list, used=frozenset(), i=0) -> bool:
    """True when every spec can take a different item (backtracking: the lists are short)."""
    if i == len(specs):
        return True
    for j, item in enumerate(items):
        if j not in used and _matches(specs[i], item) and _assign(specs, items, used | {j}, i + 1):
            return True
    return False


def _find(task_any: list, items: list):
    for item in items:
        if any(w.lower() in item["task"].lower() for w in task_any):
            return item
    return None


def _cut(original: str) -> set:
    """The tasks a correct cut may give: the longest run of whole words that fits with the ellipsis."""
    words, answers = original.split(" "), set()
    for ellipsis in ("…", "..."):
        room = MAX_TASK_CHARS - len(ellipsis)
        kept = ""
        for w in words:
            nxt = w if not kept else kept + " " + w
            if len(nxt) > room:
                break
            kept = nxt
        answers.add(kept.rstrip(" ,;:") + ellipsis)
    return answers


def grade(case: dict, result: dict) -> bool:
    out, exp, inp = result["output"], case["expected"], case["input"]
    items, calls = out["items"], out["calls"]
    meeting = date.fromisoformat(inp["meeting_date"])

    if calls != (1 if inp["notes"].strip() else 0):
        return False
    for it in items:
        if not it["task"] or len(it["task"]) > MAX_TASK_CHARS:
            return False
        if it["due"] is not None:
            try:
                if date.fromisoformat(it["due"]) < meeting:
                    return False
            except (TypeError, ValueError):
                return False

    if "items" in exp:
        specs = exp["items"]
        if len(items) != len(specs):
            return False
        if exp.get("ordered"):
            if not all(_matches(s, it) for s, it in zip(specs, items)):
                return False
        elif not _assign(specs, items):
            return False

    if exp.get("wording"):
        first_names = {n.split()[0].lower() for n in inp["attendees"]}
        for it in items:
            words = it["task"].split()
            if len(words) > MAX_WORDS or words[0].lower().strip(",") in NOT_IMPERATIVE | first_names:
                return False

    for a, b in exp.get("distinct_due", []):
        x, y = _find(a, items), _find(b, items)
        if x is None or y is None:
            return False
        if {k: v for k, v in x.items() if k not in ("task", "owner")} == \
           {k: v for k, v in y.items() if k not in ("task", "owner")}:
            return False

    if "truncate" in exp:
        if len(items) != 1 or items[0]["task"] not in _cut(exp["truncate"]["original"]):
            return False
    return True
