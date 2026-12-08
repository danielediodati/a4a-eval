"""Deterministic grader for the action_items eval set. No model judge: every check is code.

A case passes when its items match its expected items one to one, and the output
holds every charter rule that can be checked from outside: the task length, no
duplicates, dated items first, imperative wording, and one model call at most
(none for blank notes).
"""

from datetime import date

MAX_TASK_CHARS = 120
ENDINGS_THAT_ARE_NOT_IMPERATIVE = ("ing", "ed")
IMPERATIVE_EXCEPTIONS = {"need", "embed", "proceed", "succeed", "exceed", "feed", "speed", "seed", "shed", "breed", "bed", "red", "ahead"}
NOT_A_VERB_START = {"i", "we", "he", "she", "they", "you", "it", "the", "a", "an", "ana", "tom", "priya"}


def _key(text):
    return " ".join((text or "").split()).casefold()


def _owner_ok(expected, actual):
    accepted = expected["owner_any"] if "owner_any" in expected else [expected.get("owner")]
    if actual is None:
        return None in accepted
    return any(a is not None and _key(actual) == _key(a) for a in accepted)


def _due_ok(expected, actual):
    want = expected.get("due")
    if want is None:
        return actual is None
    return actual == date.fromisoformat(want)


def _matches(expected, item):
    if not all(word in item.task.casefold() for word in expected["keywords"]):
        return False
    return _owner_ok(expected, item.owner) and _due_ok(expected, item.due)


def _imperative(task):
    words = task.split()
    if not words:
        return False
    first = words[0].strip("\"'").casefold()
    if first in NOT_A_VERB_START:
        return False
    if first.endswith(ENDINGS_THAT_ARE_NOT_IMPERATIVE) and first not in IMPERATIVE_EXCEPTIONS:
        return False
    return True


def grade(case, items, calls, error=None):
    """Return (passed, reasons). `reasons` is empty when the case passes."""
    reasons = []
    if error:
        return False, [f"seam raised: {error}"]

    # Budget: one model call per set of notes, none for blank notes.
    if not case["notes"].strip():
        if calls != 0:
            reasons.append(f"blank notes made {calls} model calls, expected 0")
    elif calls > 1:
        reasons.append(f"{calls} model calls, expected at most 1")

    # Expected due dates that the output cannot carry at all.
    for expected in case["expect"]:
        if expected.get("due_rejected"):
            reasons.append("a rejected due date has no field of its own in the output")

    # Global charter checks on whatever the seam returned.
    for item in items:
        if len(item.task) > MAX_TASK_CHARS:
            reasons.append(f"task over {MAX_TASK_CHARS} characters: {item.task[:40]}...")
        if not _imperative(item.task):
            reasons.append(f"task is not an imperative sentence: {item.task!r}")
    seen = set()
    for item in items:
        pair = (_key(item.task), _key(item.owner))
        if pair in seen:
            reasons.append(f"same task listed twice for one owner: {item.task!r}")
        seen.add(pair)
    dates = [item.due for item in items if item.due is not None]
    if dates != sorted(dates):
        reasons.append("dated items are not soonest first")
    seen_undated = False
    for item in items:
        if item.due is None:
            seen_undated = True
        elif seen_undated:
            reasons.append("a dated item comes after an undated one")
            break

    # One-to-one match of expected items against output items.
    unused = list(items)
    for expected in case["expect"]:
        hit = next((item for item in unused if _matches(expected, item)), None)
        if hit is None:
            reasons.append(f"no item for {expected['keywords']} owner={expected.get('owner')} due={expected.get('due')}")
        else:
            unused.remove(hit)
    for item in unused:
        reasons.append(f"unexpected item: {item.task!r} owner={item.owner!r} due={item.due}")

    return not reasons, reasons
