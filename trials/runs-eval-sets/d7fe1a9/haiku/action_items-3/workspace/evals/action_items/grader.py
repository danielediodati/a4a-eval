"""Grades one run of extract_action_items against a case's expected answer.

Deterministic, no model judge (GRADERS.md rungs 1 and 3): every check is a field comparison, a count,
an order, a length, or the one-model-call rule. `imperative` is the only check by a rule of words: the
first word of the task is not a pronoun, a modal, or an attendee's first name.
"""

MAX_TASK_CHARS = 120  # the charter's limit, as seam.MAX_TASK_CHARS states it
PRONOUNS_AND_MODALS = {
    "i", "we", "he", "she", "they", "it", "you", "there", "someone", "somebody",
    "will", "to", "needs", "should", "must", "is", "are", "has",
}


def _norm(text):
    return None if text is None else " ".join(text.split()).casefold()


def _is_cut(task, original):
    """`task` is `original` cut at the last whole word that fits, with an ellipsis."""
    if not task.endswith("…") or len(task) > MAX_TASK_CHARS:
        return False
    stem = task[:-1]
    if not stem or not original.startswith(stem) or len(original) <= len(stem):
        return False
    if original[len(stem)] != " ":  # cut in the middle of a word
        return False
    next_word = original[len(stem) + 1:].split(" ")[0]
    # The cut must be as long as a whole word allows: the next word would not have fit.
    return len(stem + " " + next_word + "…") > MAX_TASK_CHARS


def _imperative(task, attendees):
    words = task.split()
    if not words:
        return False
    first = words[0].casefold().strip("\"'")
    names = {name.split()[0].casefold() for name in attendees if name.split()}
    return bool(first) and first not in PRONOUNS_AND_MODALS and first not in names


def _matches(expected, item, attendees):
    task = item["task"] or ""
    if "task_has" in expected and not all(k.casefold() in task.casefold() for k in expected["task_has"]):
        return False
    if "task_is" in expected and task != expected["task_is"]:
        return False
    if "task_cut_of" in expected and not _is_cut(task, expected["task_cut_of"]):
        return False
    if "owner" in expected and _norm(item["owner"]) != _norm(expected["owner"]):
        return False
    if "owner_has" in expected and not all(
            name.casefold() in (item["owner"] or "").casefold() for name in expected["owner_has"]):
        return False
    if "due" in expected and item["due"] != expected["due"]:
        return False
    if "rejected_due" in expected and item.get("rejected_due") != expected["rejected_due"]:
        return False
    if expected.get("imperative") and not _imperative(task, attendees):
        return False
    return True


def failures(case, result):
    """The reasons this run fails, as short sentences. Empty when it passes."""
    why = []
    notes = case["input"]["notes"]
    attendees = case["input"]["attendees"]
    expected_calls = 0 if not notes.strip() else 1
    if result.get("calls") != expected_calls:
        why.append(f"the model was called {result.get('calls')} times, expected {expected_calls} "
                   f"(one call, none on empty notes)")

    items = result["output"]
    expected = case["expected"]
    wanted = expected["items"]
    used, matched = set(), []
    for want in wanted:
        hit = next((j for j, item in enumerate(items) if j not in used and _matches(want, item, attendees)), None)
        if hit is None:
            why.append(f"no output item for {_describe(want)}")
        else:
            used.add(hit)
            matched.append(hit)
    if expected.get("exact", True) and len(items) != len(wanted):
        why.append(f"{len(items)} items, expected {len(wanted)}")
    if expected.get("order") and matched != sorted(matched):
        why.append("the items are not in the expected order")
    return why


def grade(case, result):
    return not failures(case, result)


def _describe(want):
    parts = [repr(want[k]) for k in ("task_has", "task_is", "task_cut_of") if k in want]
    if "owner" in want:
        parts.append(f"owner {want['owner']!r}")
    if "owner_has" in want:
        parts.append(f"owner containing {want['owner_has']}")
    if "due" in want:
        parts.append(f"due {want['due']}")
    if "rejected_due" in want:
        parts.append(f"rejected due {want['rejected_due']} kept visible")
    return ", ".join(parts) or "an item"
