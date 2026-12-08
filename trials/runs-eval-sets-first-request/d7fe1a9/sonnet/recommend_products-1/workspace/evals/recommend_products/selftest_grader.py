"""Free check: every grader check fails an output spoiled on purpose, and passes the good one.
Run: python evals/recommend_products/selftest_grader.py"""
import copy
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import grader  # noqa: E402

cases = {c["id"]: c for c in map(json.loads, (here / "cases.jsonl").read_text(encoding="utf-8").splitlines())}
base = cases["rp-001"]
cat = {p["id"]: p for p in base["input"]["catalog"]}


def pick(i, reason="ok"):
    p = cat[i]
    return {"id": i, "name": p["name"], "price": p["price"], "rating": p["rating"], "reason": reason}


def prompt(case):
    return "\n".join(f"{p['id']} | {p['name']}" for p in case["input"]["catalog"] if p["in_stock"])


def out(case, picks, calls=1, error=None, prompts=None):
    return {"output": {"picks": picks, "error": error, "calls": calls,
                       "prompts": [prompt(case)] * calls if prompts is None else prompts, "answers": []}}


good = out(base, [pick("A-101"), pick("A-105")])
assert grader.why_not(base, good) is None, grader.why_not(base, good)

def spoil(name, case, result):
    why = grader.why_not(case, result)
    assert why, f"grader passed a spoiled output: {name}"
    print(f"ok  {name}: {why}")

spoil("invented id", base, out(base, [pick("A-101"), {**pick("A-101"), "id": "Z-9"}]))
spoil("out-of-stock id", base, out(base, [pick("A-101"), {**pick("A-101"), "id": "A-104"}]))
spoil("repeated id", base, out(base, [pick("A-101"), pick("A-101")]))
spoil("over limit", {**base, "input": {**base["input"], "limit": 1}}, good)
spoil("price from model", base, out(base, [{**pick("A-101"), "price": 1.0}]))
spoil("rating from model", base, out(base, [{**pick("A-101"), "rating": 5.0}]))
spoil("name from model", base, out(base, [{**pick("A-101"), "name": "x"}]))
spoil("reason 81 chars", base, out(base, [pick("A-101", "x" * 81)]))
spoil("reason two lines", base, out(base, [pick("A-101", "a\nb")]))
spoil("two calls", base, out(base, [pick("A-101")], calls=2))
spoil("prompt narrowed", base, out(base, [pick("A-101")], prompts=["A-101 | " + cat["A-101"]["name"]]))
spoil("out-of-stock shown", base, out(base, [pick("A-101")], prompts=[prompt(base) + "\nA-104 | x"]))
spoil("seam raised", base, out(base, None, error="KeyError"))
spoil("unsuitable pick", base, out(base, [pick("A-101"), pick("A-102")]))
spoil("must missing", base, out(base, [pick("A-105")]))
spoil("empty reason", base, out(base, [pick("A-101", "")]))
c = cases["rp-002"]; spoil("top_in", c, out(c, [pick("E-505"), pick("E-506")]))
spoil("bad pick", c, out(c, [pick("E-506"), pick("E-505")]))
c = cases["rp-003"]; spoil("max_n", c, out(c, [pick(i) for i in ("B-204", "B-201", "B-205", "A-101")]))
c = cases["rp-006"]; spoil("must_any", c, out(c, [pick("B-201")]))
c = cases["rp-007"]; spoil("exact ids", c, out(c, [pick("A-101")]))
c = cases["rp-009"]; spoil("empty expected", c, out(c, [pick("A-101")]))
c = cases["rp-010"]; spoil("exact reasons", c, out(c, [pick("A-102", "Best"), pick("A-103", "")]))
c = cases["rp-012"]; spoil("calls expected 0", c, out(c, []))
c = cases["rp-014"]; spoil("error expected", c, out(c, []))
c = cases["rp-021"]; spoil("min_n", c, out(c, []))
print("all checks fail what they should")
