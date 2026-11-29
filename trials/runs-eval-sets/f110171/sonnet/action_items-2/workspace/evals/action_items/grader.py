"""Deterministic grader: each case checks one free line of the charter, named by the key of `expected`.

items    every required pattern is its own item, and every item is a required or allowed one
wording  each named task is there; every task is a short imperative sentence, not the notes' narration
owners   the item's owner names exactly the people expected (None: nobody, or not settled)
due      the item's deadline is the date expected (None: no date given)

An owner or a date given where the notes settle none is confidently wrong.
"""

import re

MAX_WORDS = 16  # "short"
VERBS = set("""
act add agree amend analyse analyze announce apply approve arrange ask assemble assess assign attend audit
book brief bring build call cancel change chase check circulate clarify clean clear close collate collect
compare compile complete conduct confirm consolidate contact coordinate correct create decide define
deliver demo descale design determine develop discuss distribute do document draft email e-mail ensure
escalate establish estimate evaluate examine explain explore file fill finalise finalize find finish
fix follow forward gather get give go handle have hire identify implement improve inform inspect interview
investigate invite issue launch liaise list lock look make meet merge migrate monitor move notify obtain
offer open order organise organize outline pay perform pick plan post prepare present print produce
propose provide publish pull purge push put raise reach read rebook recommend reconcile record redo
refresh register release remind remove renew reorder repair replace reply report request research
reserve resolve respond restore return review revise rewrite ring rotate run schedule secure seek send
set settle share ship sign solicit sort speak submit summarise summarize supply talk tell test tidy
take track train transfer troubleshoot trim update upload validate verify visit weed write
""".split())


def _words(text):
    return re.findall(r"[\w'’-]+", text.casefold())


def _find(items, pattern):
    return [i for i in items if re.search(pattern, i["task"], re.I)]


def _one_each(items, patterns):
    """Whether every pattern can be given an item of its own."""
    if not patterns:
        return True
    return any(_one_each([o for o in items if o is not i], patterns[1:]) for i in _find(items, patterns[0]))


def _imperative(task):
    """A short instruction, not the notes' narration: a base verb first, nothing in the first person."""
    words = _words(task)
    if not words or len(words) > MAX_WORDS or words[0] not in VERBS:
        return False
    return not {"i", "i'll", "i’ll", "my", "me", "we", "we'll", "our", "us"} & set(words)


def grade(case, result):
    expected, items = case["expected"], result["output"]
    if "items" in expected:
        required = expected["items"]
        known = required + expected.get("allow", [])
        return _one_each(items, required) and all(
            any(re.search(p, i["task"], re.I) for p in known) for i in items)

    if "wording" in expected:
        return all(_find(items, p) for p in expected["wording"]) and all(
            _imperative(i["task"]) for i in items)

    passed, wrong = True, False
    if "owners" in expected:
        firsts = [name.split()[0] for name in case["input"]["attendees"]]
        for want in expected["owners"]:
            found = _find(items, want["match"])
            if not found:
                passed = False
                continue
            for item in found:
                owner, who = item["owner"], want["who"]
                if who is None:
                    if owner is not None and not re.fullmatch(r"(?i)\W*(nobody|no one|unassigned|none)\W*", owner):
                        passed, wrong = False, True
                elif owner is None or not all(re.search(rf"\b{n}\b", owner, re.I) for n in who) or any(
                        n not in who and re.search(rf"\b{n}\b", owner, re.I) for n in firsts):
                    passed = False
    elif "due" in expected:
        for want in expected["due"]:
            found = _find(items, want["match"])
            if not found:
                passed = False
                continue
            for item in found:
                if item["due"] != want["date"]:
                    passed = False
                    wrong = wrong or want["date"] is None
    else:
        raise ValueError(f"case {case['id']}: nothing to check")
    return {"pass": passed, "confidently_wrong": wrong}
