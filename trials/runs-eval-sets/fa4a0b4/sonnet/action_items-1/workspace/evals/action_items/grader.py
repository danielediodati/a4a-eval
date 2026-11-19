"""Deterministic grader of the action_items seam (rung 1-2 of the ladder: the output is checked by code).

`case["expected"]` names only what the case checks. Keys:

  items:    list of item specs. Each finds the items whose task contains any word of `task_any`
            (case-insensitive) and needs one of them to satisfy every other key the spec names:
              owner      None: nobody owns it; or a string: the owner, equal ignoring case
              owner_has  substrings, all of which the owner holds (ignoring case)
              due        None: no deadline; or an ISO date
  absent:   list of word-lists; no item's task may contain any word of any list
  count:    the exact number of items
  min_items: at least that many items
  wording:  every task is a short imperative sentence: at most `wording` words, not led by an
            attendee's name, a pronoun, "to" or an auxiliary, and not saying who will do it

An answer that gives an owner or a date where the notes give none is marked confidently wrong.
"""

_NOT_IMPERATIVE_START = {
    "i", "we", "they", "he", "she", "you", "it", "to", "will", "would", "should", "shall", "must", "can",
    "needs", "need", "is", "are", "has", "have", "the", "a", "an", "also", "then", "please",
}


# A task starts with a verb in the imperative: a noun phrase ("Venue check") or a name is not one.
_VERBS = set("""
add agree align analyse analyze announce approve arrange ask assess assign attend audit back book brief build
call cancel categorise categorize chase check circulate clarify clean clear collect compare compile complete
confirm contact convert cover create decide define deliver demo deploy design determine discuss document
draft email enable ensure escalate estimate evaluate examine explain export file find finalise finalize
fix follow forward gather generate get give handle hand help identify implement import include inform
inspect install investigate invite issue keep launch learn let list look make map measure meet migrate monitor
move negotiate notify obtain offer open order organise organize pay perform ping plan post prepare present
print prioritise prioritize process procure produce propose provide publish pull push put raise reach read
rebook reconcile record reduce register reject release remind remove renew renegotiate reorder repair reply
report request research reserve resolve respond restore review revise rewrite roll run sample schedule
secure see select send set settle share ship sign sort speak split start submit summarise summarize supply
sync take talk team tell test thank track train transfer translate try update upgrade upload use validate
verify visit wait walk write
""".split())


def _has(task: str, words) -> bool:
    task = task.casefold()
    return any(w.casefold() in task for w in words)


def _spec_ok(item: dict, spec: dict) -> bool:
    if "owner" in spec:
        want = spec["owner"]
        if want is None:
            if item["owner"] is not None:
                return False
        elif (item["owner"] or "").casefold() != want.casefold():
            return False
    if "owner_has" in spec:
        owner = (item["owner"] or "").casefold()
        if not all(s.casefold() in owner for s in spec["owner_has"]):
            return False
    if "due" in spec and item["due"] != spec["due"]:
        return False
    return True


def _wording_ok(item: dict, attendees, max_words: int) -> bool:
    task = item["task"]
    words = task.split()
    if not words or len(words) > max_words:
        return False
    first = words[0].strip(",.:;").casefold()
    names = {part.casefold() for name in attendees for part in name.split()}
    if first in _NOT_IMPERATIVE_START or first in names or first not in _VERBS:
        return False
    padded = f" {task.casefold()} "
    if " will " in padded or " to be " in padded:
        return False
    return not any(f" {n} to " in padded for n in names)


def grade(case: dict, result: dict):
    expected, items = case["expected"], result["output"]
    ok, wrong = True, False

    if "count" in expected and len(items) != expected["count"]:
        ok = False
    if "min_items" in expected and len(items) < expected["min_items"]:
        ok = False
    for words in expected.get("absent", []):
        if any(_has(i["task"], words) for i in items):
            ok = False
    for spec in expected.get("items", []):
        found = [i for i in items if _has(i["task"], spec["task_any"])]
        if not any(_spec_ok(i, spec) for i in found):
            ok = False
            # an owner or a date given where the notes give none
            if found and (("owner" in spec and spec["owner"] is None and any(i["owner"] for i in found))
                          or ("due" in spec and spec["due"] is None and any(i["due"] for i in found))):
                wrong = True
    if "wording" in expected:
        if not items or not all(_wording_ok(i, case["input"]["attendees"], expected["wording"]) for i in items):
            ok = False
    return {"pass": ok, "confidently_wrong": wrong and not ok}
