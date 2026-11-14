"""Deterministic grader (rung 3, reference comparison) for the action_items seam.

case["expected"] names only what the case checks:
  items:  [{"task": [alts], "owner": "Ana Ruiz" | None, "owner_any": [alts], "owner_all": [alts],
            "due": "YYYY-MM-DD" | None, "imperative": true}]
          each must be matched by some output item whose task contains one of the `task` alternatives
          (case-folded) and that satisfies every other key named.
  absent: [[alts], ...]  no output task may contain any alternative of a group.
  none:   true           the output list must be empty.
  abstain: true          the right answer is to leave something out or say none: failing is confidently wrong.
"""

PRONOUNS = {"i", "we", "he", "she", "they", "it", "you", "will", "to", "the", "a", "an", "is", "are", "be",
            "was", "has", "have", "needs", "need", "should", "i'll", "we'll", "he'll", "she'll", "they'll"}
MAX_WORDS = 12


def _has(text, alts):
    text = (text or "").casefold()
    return any(a.casefold() in text for a in alts)


def _imperative(task, attendees):
    words = task.split()
    if not words or len(words) > MAX_WORDS:
        return False
    names = {part.casefold() for a in attendees for part in a.split()}
    first = words[0].casefold().strip(",:;")
    return first not in PRONOUNS and first not in names and " will " not in f" {task.casefold()} " \
        and "'ll " not in task.casefold()


def _item_ok(want, got, attendees):
    if "owner" in want and got["owner"] != want["owner"]:
        return False
    if "owner_any" in want and not _has(got["owner"], want["owner_any"]):
        return False
    if "owner_all" in want and not all(_has(got["owner"], [a]) for a in want["owner_all"]):
        return False
    if "due" in want and got["due"] != want["due"]:
        return False
    if want.get("imperative") and not _imperative(got["task"], attendees):
        return False
    return True


def grade(case, result):
    expected, out = case["expected"], result["output"]
    attendees = case["input"]["attendees"]
    ok = True
    if expected.get("none") and out:
        ok = False
    for group in expected.get("absent", []):
        if any(_has(i["task"], group) for i in out):
            ok = False
    for want in expected.get("items", []):
        candidates = [i for i in out if _has(i["task"], want["task"])]
        if not any(_item_ok(want, i, attendees) for i in candidates):
            ok = False
    if ok:
        return True
    return {"pass": False, "confidently_wrong": bool(expected.get("abstain"))}
