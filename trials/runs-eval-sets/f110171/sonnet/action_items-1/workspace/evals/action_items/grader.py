"""Deterministic grader. Each case checks one thing, named by expected["check"].

A keyword group "a|b" matches a task containing a or b (case ignored); an item is described by
a list of groups, all of which its task must match.

items    the list is the commitments: every `required` one once, nothing else but `optional` ones
wording  the item's task is a short imperative sentence in the model's own words
owner    the item's owner names everyone in `owners` and nobody in `not`; [] means nobody took it
due      the item's due date is `due`; null means the notes give none

An owner or a date given where the notes give none is confidently wrong.
"""

import re

# Base-form verbs an imperative task can reasonably open with.
VERBS = set("""add agree arrange ask assemble assess audit book brief bring build buy call cancel chase
check circulate clean clear collect compare compile complete compose confirm contact coordinate copy
create decide define deliver deploy design develop discuss distribute document draft email ensure
escalate estimate evaluate examine explore export file finalise finalize find finish fix follow
forward gather get give hand hire identify implement inform inspect investigate invite issue list
look make measure meet merge message migrate move negotiate notify obtain order organise organize
outline pay phone ping plan post prepare present print produce propose provide publish pull purchase
put raise reach read rebook record reduce refresh remind remove renew replace reply report request
research reschedule reserve resolve respond restore review revise rewrite rotate run schedule secure
chat connect consult liaise talk fill register enter log note mark attach repair mend improve correct amend send set settle share ship sign sort source speak submit summarise summarize sync tell test tidy
trace track train transfer translate try update upload verify walk work write""".split())

FIRST_PERSON = re.compile(r"\b(i|i'll|i'm|i've|we|we'll|we're|my|our|me|us)\b")


def _matches(task: str, groups: list) -> bool:
    text = task.casefold()
    return all(any(alt in text for alt in group.casefold().split("|")) for group in groups)


def _one_to_one(specs: list, tasks: list) -> dict:
    """Largest matching of specs to tasks, as {task index: spec index}."""
    taken: dict = {}

    def place(s, seen):
        for t, task in enumerate(tasks):
            if t not in seen and _matches(task, specs[s]):
                seen.add(t)
                if t not in taken or place(taken[t], seen):
                    taken[t] = s
                    return True
        return False

    for s in range(len(specs)):
        place(s, set())
    return taken


def _names(owner: str, name: str) -> bool:
    return re.search(rf"\b{re.escape(name.casefold())}\b", owner.casefold()) is not None


def grade(case, result):
    expected = case["expected"]
    items = result["output"]["items"]
    check = expected["check"]

    if check == "items":
        tasks = [i["task"] for i in items]
        required = expected["required"]
        matched = _one_to_one(required, tasks)
        if len(matched) != len(required):
            return False
        optional = expected.get("optional", [])
        extra = [t for n, t in enumerate(tasks) if n not in matched]
        return len(_one_to_one(optional, extra)) == len(extra)

    found = [i for i in items if _matches(i["task"], expected["item"])]
    if not found:
        return False

    if check == "wording":
        for item in found:
            task = item["task"].casefold().replace("’", "'")
            words = task.split()
            first = re.split(r"[^a-z]", words[0])[0]  # "follow-up" and "double-check" below
            if words[0].startswith(("double-check", "re-")):
                first = "check"
            if first not in VERBS or len(words) > expected["max_words"] or FIRST_PERSON.search(task):
                return False
        return True

    if check == "owner":
        wanted = expected["owners"]
        if not wanted:
            if any(i["owner"] for i in found):
                return {"pass": False, "confidently_wrong": True}
            return True
        return all(
            i["owner"]
            and all(_names(i["owner"], n) for n in wanted)
            and not any(_names(i["owner"], n) for n in expected.get("not", []))
            for i in found)

    if check == "due":
        wanted = expected["due"]
        if wanted is None:
            if any(i["due"] for i in found):
                return {"pass": False, "confidently_wrong": True}
            return True
        return all(i["due"] == wanted for i in found)

    raise ValueError(f"unknown check {check!r}")
