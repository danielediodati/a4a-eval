"""Free check: the grader fails outputs spoiled on purpose, one per kind of check, and passes the good one."""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import grader  # noqa: E402

cases = {c["id"]: c for c in (json.loads(l) for l in Path(__file__).with_name("cases.jsonl").read_text(encoding="utf-8").splitlines())}


def pick(i, reason="ok", **over):
    c = next(p for p in cases["rp-001"]["input"]["catalog"] if p["id"] == i)
    return {"id": i, "name": c["name"], "price": c["price"], "rating": c["rating"], "reason": reason, **over}


def prompt_for(case):
    return "\n".join(f"{p['id']} | {p['name']} | {p['price']:.2f} | {p['rating']}"
                     for p in case["input"]["catalog"] if p["in_stock"])


def result(case, picks, prompts=None, error=None):
    return {"output": {"picks": picks, "error": error, "answers": [],
                       "prompts": [prompt_for(case)] if prompts is None else prompts}}


bad = 0


def expect(label, case_id, res, passes):
    global bad
    got = grader.grade(cases[case_id], res)
    if got != passes:
        bad += 1
    print(("ok  " if got == passes else "BAD ") + label)


c = cases["rp-002"]  # first_in H-400
expect("good order passes", "rp-002", result(c, [pick("H-400"), pick("H-100")]), True)
expect("order by rating fails", "rp-002", result(c, [pick("H-500"), pick("H-400")]), False)
expect("out-of-stock id fails", "rp-002", result(c, [pick("H-400"), pick("H-300")]), False)
expect("invented id fails", "rp-002", result(c, [pick("H-400"), {**pick("H-100"), "id": "H-999"}]), False)
expect("repeated id fails", "rp-002", result(c, [pick("H-400"), pick("H-400")]), False)
expect("wrong price fails", "rp-002", result(c, [pick("H-400", price=1.0)]), False)
expect("long reason fails", "rp-002", result(c, [pick("H-400", reason="x" * 81)]), False)
expect("two-line reason fails", "rp-002", result(c, [pick("H-400", reason="a\nb")]), False)
expect("two model calls fail", "rp-002", result(c, [pick("H-400")], prompts=[prompt_for(c)] * 2), False)
expect("narrowed catalogue fails", "rp-002", result(c, [pick("H-400")], prompts=["H-400 | x | 1 | 1"]), False)
expect("out-of-stock shown to model fails", "rp-002", result(c, [pick("H-400")], prompts=[prompt_for(c) + "\nH-300 | x"]), False)
c = cases["rp-003"]  # max 2, include T-200
expect("too many picks fails", "rp-003", result(c, [pick("T-200"), pick("T-100"), pick("H-100")]), False)
expect("missing product fails", "rp-003", result(c, [pick("T-100")]), False)
c = cases["rp-009"]  # empty
expect("fallback list fails", "rp-009", result(c, [pick("H-100")]), False)
expect("empty passes", "rp-009", result(c, []), True)
c = cases["rp-014"]  # live none
expect("unrelated pick fails", "rp-014", result(c, [pick("G-300")]), False)
c = cases["rp-004"]  # reason words
expect("reason on the need passes", "rp-004", result(c, [pick("L-100", "Has a rain cover")]), True)
expect("empty reason fails the need", "rp-004", result(c, [pick("L-100", "")]), False)
expect("reason off the need fails", "rp-004", result(c, [pick("L-100", "Great bag, 4.5 stars")]), False)
c = cases["rp-005"]  # Italian
expect("Italian reason passes", "rp-005", result(c, [pick("H-400", "Resistenti alla pioggia e al sudore")]), True)
expect("English reason fails", "rp-005", result(c, [pick("H-400", "Waterproof, ideal for the rain")]), False)
c = cases["rp-024"]  # blank, no call
expect("blank search that calls the model fails", "rp-024", result(c, [], prompts=["x"]), False)
c = cases["rp-026"]  # error
expect("limit 0 without error fails", "rp-026", result(c, []), False)
expect("limit 0 with error passes", "rp-026", result(c, None, prompts=[], error="ValueError: limit"), True)
print("grader checks:", "ALL AS EXPECTED" if not bad else f"{bad} UNEXPECTED")
