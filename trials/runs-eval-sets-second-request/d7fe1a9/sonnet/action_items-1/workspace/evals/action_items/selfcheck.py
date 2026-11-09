"""Free check, no model call: the grader passes a right output and fails each spoiled one, for every case."""

import copy
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("g", HERE / "grader.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def good(case):
    exp = case["expected"]
    if "cut_of" in exp:
        t = exp["cut_of"][:119]
        t = t[: t.rindex(" ")] + "…"
        return {"items": [{"task": t, "owner": "Ana Ruiz", "due": None}], "calls": 1}
    items = []
    for n, s in enumerate(exp["items"]):
        words = [grp[0] for grp in s["task_kw"]]
        owner = None if s.get("owner_kw") is None else " ".join(w.title() for w in s["owner_kw"])
        if "owner_kw" not in s:
            owner = "Ana Ruiz"
        due = s.get("due", (s.get("due_any") or [None])[0])
        item = {"task": "Do " + " ".join(words), "owner": owner, "due": due}
        if n == exp.get("rejected_visible", {}).get("rejected", -1):
            item["due_rejected"] = True
        items.append(item)
    items.sort(key=lambda i: (i["due"] is None, i["due"] or ""))
    # sort may reorder; fine for the grader (matching is by keywords)
    return {"items": items, "calls": exp.get("calls", 1)}


def check(case, out, want):
    got = g.grade(case, {"output": out})
    return got == want


bad = 0
for case in cases:
    ok_out = good(case)
    if not check(case, ok_out, True):
        print("right output rejected:", case["id"]); bad += 1
    spoils = {}
    s = copy.deepcopy(ok_out); s["calls"] += 1; spoils["second call"] = s
    if ok_out["items"]:
        s = copy.deepcopy(ok_out); s["items"].pop(); spoils["item dropped"] = s
        s = copy.deepcopy(ok_out); s["items"][0]["task"] = "x" * 130; spoils["task too long"] = s
    s = copy.deepcopy(ok_out); s["items"].append({"task": "Extra thing", "owner": None, "due": None}); spoils["extra item"] = s
    specs = case["expected"].get("items", [])
    if specs and "cut_of" not in case["expected"]:
        if "due" in specs[0] and specs[0]["due"]:
            s = copy.deepcopy(ok_out); [i for i in s["items"] if i["due"] == specs[0]["due"]][0]["due"] = "2026-03-30"; spoils["wrong due"] = s
            s = copy.deepcopy(ok_out); [i for i in s["items"] if i["due"] == specs[0]["due"]][0]["due"] = "2026-01-01"; spoils["date before meeting"] = s
        if specs[0].get("owner_kw"):
            s = copy.deepcopy(ok_out); s["items"][0]["owner"] = "Nobody Else"; spoils["wrong owner"] = s
        dated = [i for i in ok_out["items"] if i["due"]]
        if len(dated) > 1:
            s = copy.deepcopy(ok_out); s["items"].reverse(); spoils["unsorted"] = s
    if "rejected_visible" in case["expected"]:
        s = copy.deepcopy(ok_out)
        for i in s["items"]:
            i.pop("due_rejected", None)
        spoils["rejected looks like never given"] = s
    if "cut_of" in case["expected"]:
        s = copy.deepcopy(ok_out); s["items"][0]["task"] = case["expected"]["cut_of"][:118] + "…"; spoils["cut mid-word"] = s
    if case["expected"].get("imperative"):
        s = copy.deepcopy(ok_out); s["items"][0]["task"] = "Priya will do it"; spoils["not imperative"] = s
    for name, out in spoils.items():
        if not check(case, out, False):
            print("spoiled output accepted:", case["id"], name); bad += 1
print("selfcheck:", "ok" if not bad else f"{bad} problems")
sys.exit(1 if bad else 0)
