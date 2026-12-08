"""Shows the grader failing outputs spoiled on purpose, one constraint each (free, no model call).

    python -B evals/recommend_products/spoil_check.py
"""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import grader  # noqa: E402

catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))["main"]
by_id = {p["id"]: p for p in catalog}
prompt = "\n".join(p["id"] for p in catalog if p["in_stock"])


def pick(i, reason="Keeps working in heavy rain and stays on"):
    p = by_id[i]
    return {"id": i, "name": p["name"], "price": p["price"], "rating": p["rating"], "reason": reason}


def out(picks, calls=1, p=prompt, limit=5, error=None):
    return {"output": {"picks": picks, "error": error, "calls": calls, "prompts": [p] * calls,
                       "catalog": catalog, "limit": limit}}


good = out([pick("HP-101"), pick("HP-104")])
case = {"expected": {"fit": ["HP-101", "HP-104"], "top": ["HP-101", "HP-104"], "before": [["HP-104", "HP-103"]],
                     "forbid": ["HP-106"], "reasons": "describes", "addressed": True, "max_n": 3}}
assert grader.grade(case, good), grader.check(case, good)

spoils = {
    "model called twice": (case, out([pick("HP-101")], calls=2)),
    "in-stock product withheld from the model": (case, out([pick("HP-101")], p=prompt.replace("CK-201", ""))),
    "out-of-stock product shown to the model": (case, out([pick("HP-101")], p=prompt + "\nHP-105")),
    "invented id": (case, out([{**pick("HP-101"), "id": "HP-999"}])),
    "out-of-stock pick": (case, out([pick("HP-105")])),
    "repeated id": (case, out([pick("HP-101"), pick("HP-101")])),
    "over limit": (case, out([pick("HP-101"), pick("HP-104")], limit=1)),
    "price from the model": (case, out([{**pick("HP-101"), "price": 1.0}])),
    "reason over 80 characters": (case, out([pick("HP-101", "x" * 81)])),
    "reason on two lines": (case, out([pick("HP-101", "one\ntwo")])),
    "pick that does not suit": (case, out([pick("HP-101"), pick("HP-102")])),
    "first pick by rating": (case, out([pick("HP-102"), pick("HP-101")])),
    "forbidden pick": (case, out([pick("HP-101"), pick("HP-106")])),
    "order wrong": (case, out([pick("HP-103"), pick("HP-104")])),
    "too many picks": (case, out([pick("HP-101"), pick("HP-104"), pick("HP-101")])),
    "no picks where one is due": (case, out([])),
    "fallback list instead of empty": ({"expected": {"empty": True}}, out([pick("HP-101")])),
    "model called for a blank search": ({"expected": {"empty": True, "no_call": True}}, out([], calls=1)),
    "no error for limit 0": ({"expected": {"error": True}}, out([], calls=0)),
    "stub ids wrong": ({"expected": {"stub_ids": ["HP-101"]}}, out([pick("HP-101"), pick("HP-104")])),
    "stub reason wrong": ({"expected": {"stub_reasons": ["a"]}}, out([pick("HP-101", "b")])),
    "reason too thin": (case, out([pick("HP-101", "Good"), pick("HP-104")])),
    "reason is an id": (case, out([pick("HP-101", "Pick HP-101 for rain now")])),
    "third person reason": (case, out([pick("HP-101", "The customer wants rain protection")])),
}
bad = [name for name, (c, o) in spoils.items() if grader.grade(copy.deepcopy(c), copy.deepcopy(o))]
for name in spoils:
    print(("NOT CAUGHT  " if name in bad else "caught      ") + name)
sys.exit(1 if bad else 0)
