"""Deterministic grader for `action_items`. Each case's `expected` holds one of four checks.

items    what counts: each matcher is met by its own item, and there is no other item
wording  every task is a short imperative sentence, and together they name what `names` lists
owners   who owns the item(s) matched by `about`
dues     the deadline of the item(s) matched by `about`

A matcher's `about` is a list of word groups: a task matches when it holds a word of every group.
A word is matched from its start, so "invoic" covers "invoice" and "invoicing".
"""

import re

MAX_WORDS = 15

# Base forms a task may open with.
VERBS = set("""
add agree align analyse analyze announce answer apply approve arrange ask assemble assess assign audit back book
brief bring budget build buy calculate call cancel chase check choose circulate clarify clean clear close collate
collect combine compare compile complete confirm connect consolidate contact convert coordinate copy correct create
cut debug decide define delete deliver demo deploy design determine develop diagnose discuss disable distribute
document double-check draft draw email enable ensure escalate estimate evaluate examine explore export extend
figure file fill finalise finalize find finish fix flag follow forward gather get give hand hire hold identify
implement import improve include inform inspect install interview investigate invite invoice issue join keep
launch let list load locate log look mail make map measure meet merge message migrate monitor move negotiate
notify obtain offer onboard open order organise organize outline pay phone ping plan post prepare present
prioritise prioritize print produce propose prototype provide publish pull purchase push put raise reach read
rebook recheck record recruit reduce refresh register release remind remove rename renew reorder repair replace
reply report request reschedule research reserve resend reset resolve respond restart retest return review revise
rewrite roll rotate run save schedule scope secure see seek select send set settle share ship show sign sketch
solicit sort source speak start submit summarise summarize supply survey swap sync take talk tell test tidy
total track train transfer translate trial trim try turn update upgrade upload validate verify visit walk
warn work write
act attend do go look pick redo
""".split())

NOT_IMPERATIVE = re.compile(
    r"\b(will|shall|should|would|needs? to|has to|have to|going to|agreed to|committed to|promised to|i'll|we'll)\b")


def _has(text: str, word: str) -> bool:
    return re.search(r"(?<!\w)" + re.escape(word.casefold()), text.casefold()) is not None


def _about(task: str, groups: list) -> bool:
    return all(any(_has(task, w) for w in group) for group in groups)


def _one_each(matchers: list, tasks: list) -> bool:
    """Whether the tasks pair off with the matchers, one task per matcher and none left over."""
    if len(matchers) != len(tasks):
        return False
    if not matchers:
        return True
    return any(_about(task, matchers[0]["about"]) and _one_each(matchers[1:], tasks[:i] + tasks[i + 1:])
               for i, task in enumerate(tasks))


def _imperative(task: str) -> bool:
    words = task.split()
    if not words or len(words) > MAX_WORDS or NOT_IMPERATIVE.search(task.casefold().replace("’", "'")):
        return False
    first = words[0].casefold().strip(",:;\"'`*")
    return first in VERBS or (first.startswith("re-") and first[3:] in VERBS)


def _people(owner: str, name: str) -> bool:
    return re.search(r"(?<!\w)" + re.escape(name.casefold()) + r"(?!\w)", owner.casefold()) is not None


def grade(case: dict, result: dict):
    expected = case["expected"]
    items = result["output"]["items"]

    if "items" in expected:
        return _one_each(expected["items"], [i["task"] for i in items])

    if "wording" in expected:
        tasks = [i["task"] for i in items]
        return (bool(tasks) and all(_imperative(t) for t in tasks)
                and all(any(_about(t, [group]) for t in tasks) for group in expected["wording"]["names"]))

    if "owners" in expected:
        passed, wrong = True, False
        attendees = [a.split()[0] for a in case["input"]["attendees"]]
        for want in expected["owners"]:
            found = [i for i in items if _about(i["task"], want["about"])]
            if not found:
                passed = False
                continue
            owners = [i["owner"] for i in found if i["owner"]]
            if want["owner"] is None:
                # Nobody took it: no owner, or words that say it is still open. A name is a guess.
                if any(not re.search(r"\b(or|tbd|tbc|unassigned|someone|nobody)\b|\?", o.casefold()) for o in owners):
                    passed, wrong = False, True
                continue
            said = " ; ".join(owners)  # several people: in one field, or one item each
            others = [n for n in attendees + want.get("not", []) if n not in want["owner"]]
            if not all(_people(said, n) for n in want["owner"]) or any(_people(said, n) for n in others):
                passed = False
        return {"pass": passed, "confidently_wrong": wrong}

    passed, wrong = True, False
    for want in expected["dues"]:
        found = [i for i in items if _about(i["task"], want["about"])]
        if not found:
            passed = False
            continue
        if any(i["due"] != want["due"] for i in found):
            passed = False
            if want["due"] is None:
                wrong = True  # no deadline can be told from the notes, and one was given
    return {"pass": passed, "confidently_wrong": wrong}
