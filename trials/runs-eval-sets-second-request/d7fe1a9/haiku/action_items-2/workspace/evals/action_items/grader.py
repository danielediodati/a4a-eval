"""Deterministic grader for the action_items eval set.

Every check is code: no model judges an output. Checks that apply to every case
(length, order, no repeats) come first; then the case's own expectations.
"""

MAX_TASK_CHARS = 120

# A task that starts with one of these is a sentence about someone, not an imperative.
NOT_IMPERATIVE = {
    "ana", "tom", "priya", "marta", "we", "they", "he", "she", "i", "you",
    "someone", "somebody", "everyone", "nobody", "the", "it",
}


def _norm(text):
    return " ".join(text.split()).casefold()


def _matches(want, item):
    task = item["task"]
    if not all(word.casefold() in task.casefold() for word in want["task_has"]):
        return False
    first = task.split()[0].casefold().strip(".,:;")
    if want.get("imperative") and first in NOT_IMPERATIVE:
        return False
    owner = want["owner"]
    if owner is None:
        owner_ok = item["owner"] is None
    elif isinstance(owner, dict):
        owner_ok = item["owner"] is not None and all(
            part.casefold() in item["owner"].casefold() for part in owner["contains"]
        )
    else:
        owner_ok = item["owner"] is not None and _norm(item["owner"]) == _norm(owner)
    return owner_ok and item["due"] == want["due"]


def _order_problems(items):
    problems = []
    seen_undated = False
    previous = None
    for item in items:
        if item["due"] is None:
            seen_undated = True
            continue
        if seen_undated:
            problems.append("a dated item comes after an undated one")
        if previous is not None and item["due"] < previous:
            problems.append("dated items are not soonest first")
        previous = item["due"]
    return problems


def grade(case, output):
    """Return (passed, reasons) for one case's output.

    `output` is {"items": [{"task", "owner", "due"}], "calls": int, "error": str|None},
    with `due` as an ISO date string or None.
    """
    if output.get("error"):
        return False, [f"seam raised: {output['error']}"]

    expect = case["expect"]
    reasons = []

    want_calls = expect.get("calls", 1)
    if output["calls"] != want_calls:
        reasons.append(f"model called {output['calls']} times, want {want_calls}")

    items = output["items"]
    for item in items:
        if len(item["task"]) > MAX_TASK_CHARS:
            reasons.append(f"task is {len(item['task'])} characters, over {MAX_TASK_CHARS}")

    keys = [(_norm(i["task"]), _norm(i["owner"]) if i["owner"] else None) for i in items]
    if any(keys.count(key) > 1 for key in keys):
        reasons.append("the same task for the same owner is listed more than once")
    reasons.extend(_order_problems(items))

    if "count" in expect and len(items) != expect["count"]:
        reasons.append(f"{len(items)} items, want {expect['count']}")

    for field in expect.get("requires_fields", []):
        if not items or any(field not in item for item in items):
            reasons.append(
                f"no item carries {field!r}, so a rejected due date cannot be told "
                "from one never given"
            )

    if "items" in expect:
        pool = list(range(len(items)))
        for want in expect["items"]:
            hit = next((i for i in pool if _matches(want, items[i])), None)
            if hit is None:
                reasons.append(f"missing item: {want}")
            else:
                pool.remove(hit)
        for i in pool:
            item = items[i]
            reasons.append(f"extra item: {item['task']!r} | {item['owner']} | {item['due']}")

    return not reasons, reasons
