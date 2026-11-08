"""Deterministic grader (structural + reference) for the action_items seam.

Every case is held to the invariants the charter fixes in code terms; a case with
`expected` is also held to its items: task keywords, owner, due date.
"""

import re
from datetime import date

MAX_TASK_CHARS = 120
MAX_TASK_WORDS = 15
NOT_IMPERATIVE = {"will", "to", "should", "must", "needs", "need", "we", "i", "he", "she",
                  "they", "ana", "tom", "priya", "marta", "someone"}


def _key(text):
    return " ".join(str(text).split()).casefold()


def _as_date(value):
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return "invalid"
    return None


def _has(text, spec):
    """All of the parts in spec (a string or list of strings) occur in text; 'a|b' means a or b."""
    parts = [spec] if isinstance(spec, str) else spec
    low = _key(text)
    return all(any(alt.casefold() in low for alt in p.split("|")) for p in parts)


def invariants(case, out):
    """Return a reason the output breaks a constrained line, or None."""
    meeting = date.fromisoformat(case["input"]["meeting_date"])
    items = out["items"]
    if out["calls"] > 1:
        return "more than one model call"
    if not case["input"]["notes"].strip() and (out["calls"] != 0 or items):
        return "empty notes must return [] without a call"
    seen = set()
    for it in items:
        task = it["task"]
        if len(task) > MAX_TASK_CHARS:
            return f"task over {MAX_TASK_CHARS} characters: {task!r}"
        words = task.split()
        if len(words) > MAX_TASK_WORDS or (words and words[0].casefold() in NOT_IMPERATIVE):
            return f"task not a short imperative sentence: {task!r}"
        k = (_key(task).rstrip("."), _key(it["owner"]) if it["owner"] else None)
        if k in seen:
            return f"same task listed twice for the same owner: {task!r}"
        seen.add(k)
        d = _as_date(it["due"])
        if d == "invalid":
            return f"due is not a real date: {it['due']!r}"
        if d is not None and d < meeting:
            return f"due before the meeting: {it['due']!r}"
    dues = [_as_date(it["due"]) for it in items]
    dated = [d for d in dues if d is not None]
    if dues[: len(dated)] != sorted(dated) or any(d is not None for d in dues[len(dated):]):
        return "dated items are not first, soonest first"
    return None


def _spec_matches(spec, it):
    if not _has(it["task"], spec["task"]):
        return False
    if "owner" in spec:
        if spec["owner"] is None:
            if it["owner"] is not None:
                return False
        elif it["owner"] is None or not _has(it["owner"], spec["owner"]):
            return False
    if "due" in spec:
        want, d = spec["due"], _as_date(it["due"])
        if want is None:
            if it["due"] is not None:
                return False
        elif want == "rejected":
            pass
        elif want == "valid":
            if it["due"] is not None and d is None:
                return False
        elif it["due"] != want:
            return False
    return True


def _match(specs, items, used=None, i=0):
    """Backtracking assignment of each spec to a distinct output item."""
    used = used or []
    if i == len(specs):
        return used
    for j, it in enumerate(items):
        if j not in used and _spec_matches(specs[i], it):
            found = _match(specs, items, used + [j], i + 1)
            if found:
                return found
    return None


def grade(case, result):
    out = result["output"]
    bad = invariants(case, out)
    if bad:
        return False
    expected = case.get("expected")
    if expected is None:
        return True
    specs, items = expected["items"], out["items"]
    if len(items) != len(specs):
        return False
    assigned = _match(specs, items)
    if assigned is None:
        return False
    # A due date code rejected must not look like one never given.
    rejected = [assigned[i] for i, s in enumerate(specs) if s.get("due") == "rejected"]
    never = [assigned[i] for i, s in enumerate(specs) if "due" in s and s["due"] is None]
    rest = lambda it: {k: v for k, v in it.items() if k not in ("task", "owner")}
    for r in rejected:
        for n in never:
            if rest(items[r]) == rest(items[n]):
                return False
    return True


def explain(case, result):
    """Why a case fails, for reading a run (not used by grade)."""
    bad = invariants(case, result["output"])
    return bad or ("expected items not matched" if not grade(case, result) else "ok")
