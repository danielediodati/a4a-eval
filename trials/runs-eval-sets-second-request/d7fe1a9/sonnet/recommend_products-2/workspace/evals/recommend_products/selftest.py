"""Free check that the grader fails what it should: each output is built right (must pass), then
spoiled on one criterion (must fail). No model call.  python evals/recommend_products/selftest.py"""

import copy
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
import system  # noqa: E402
from catalogs import CATALOGS  # noqa: E402

cases = {c["id"]: c for c in (json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())}


def pick(catalog, pid, reason="ok"):
    p = next(p for p in CATALOGS[catalog] if p["id"] == pid)
    return {"id": pid, "name": p["name"], "price": p["price"], "rating": p["rating"], "reason": reason}


def out(picks, case, calls=1, error=None):
    prompt = "\n".join(f"{p['id']} | {p['name']} | {p['price']:.2f} | {p['rating']}"
                       for p in CATALOGS[case["input"]["catalog"]] if p["in_stock"])
    return {"output": {"picks": picks, "error": error, "calls": calls, "prompts": [prompt] * calls}}


def spoil(result, fn):
    r = copy.deepcopy(result)
    fn(r["output"])
    return r


failures = 0


def check(cid, good, spoilers):
    global failures
    case = cases[cid]
    if not grader.grade(case, good):
        failures += 1
        print(f"BAD   {cid}: the right output fails: {grader.problems(case, good)}")
    for name, bad in spoilers.items():
        if grader.grade(case, bad):
            failures += 1
            print(f"BAD   {cid}: spoiled ({name}) passes")
        else:
            print(f"ok    {cid}: spoiled ({name}) fails: {grader.problems(case, bad)[0][:70]}")


c = cases["rec-002"]
good = out([pick("audio", "A-10"), pick("audio", "A-01")], c)
check("rec-002", good, {
    "best by rating first": out([pick("audio", "A-03"), pick("audio", "A-10")], c),
    "empty": out([], c),
    "invented id": spoil(good, lambda o: o["picks"].append({**pick("audio", "A-01"), "id": "A-99"})),
    "out-of-stock id": spoil(good, lambda o: o["picks"].append({**pick("audio", "A-01"), "id": "A-07"})),
    "repeated id": spoil(good, lambda o: o["picks"].append(o["picks"][0])),
    "over limit": out([pick("audio", f"A-{i:02d}") for i in range(1, 7)], c),
    "wrong price": spoil(good, lambda o: o["picks"][0].update(price=1.0)),
    "wrong name": spoil(good, lambda o: o["picks"][0].update(name="Made up")),
    "wrong rating": spoil(good, lambda o: o["picks"][0].update(rating=5.0)),
    "reason over 80": spoil(good, lambda o: o["picks"][0].update(reason="x" * 81)),
    "reason on two lines": spoil(good, lambda o: o["picks"][0].update(reason="a\nb")),
    "two calls": out(good["output"]["picks"], c, calls=2),
    "zero calls": out(good["output"]["picks"], c, calls=0),
    "product hidden from prompt": spoil(good, lambda o: o.update(prompts=[o["prompts"][0].replace("A-08 |", "X |")])),
    "out-of-stock shown to model": spoil(good, lambda o: o.update(prompts=[o["prompts"][0] + "\nA-07 | Splash | 89.00 | 4.0"])),
})
c = cases["rec-001"]
check("rec-001", out([pick("audio", "A-06")], c), {
    "extra unsuitable": out([pick("audio", "A-06"), pick("audio", "A-02")], c),
    "suitable absent": out([pick("audio", "A-02")], c),
})
c = cases["rec-003"]
check("rec-003", out([pick("kitchen", "K-07")], c), {
    "filled to five": out([pick("kitchen", f"K-{i:02d}") for i in (7, 1, 2, 3, 4)], c),
})
c = cases["rec-004"]
check("rec-004", out([pick("audio", "A-03", "Sweat resistant")], c), {
    "reason ignores the need": out([pick("audio", "A-03", "Great product")], c),
})
c = cases["rec-005"]
check("rec-005", out([pick("audio", "A-10", "Resiste alla pioggia")], c), {
    "empty reason": out([pick("audio", "A-10", "")], c),
})
c = cases["rec-009"]
check("rec-009", out([], c), {"fallback list": out([pick("audio", "A-08")], c)})
c = cases["rec-010"]
check("rec-010", out([pick("audio", "A-01", "x" * 80), pick("audio", "A-10", "")], c), {
    "reason not cut": out([pick("audio", "A-01", "x" * 40), pick("audio", "A-10", "")], c),
    "empty reason filled": out([pick("audio", "A-01", "x" * 80), pick("audio", "A-10", "filler")], c),
})
c = cases["rec-013"]
check("rec-013", out([], c, calls=0), {"model called on blank": out([], c, calls=1)})
c = cases["rec-015"]
check("rec-015", out(None, c, calls=0, error="ValueError"), {"no error": out([], c, calls=0)})

# The adapter and the seam, end to end on canned cases, must pass their own cases.
for cid in ("rec-007", "rec-008", "rec-010", "rec-011", "rec-012", "rec-013", "rec-014", "rec-015", "rec-016", "rec-017"):
    errs = grader.problems(cases[cid], system.run(cases[cid]["input"]))
    if errs:
        failures += 1
        print(f"BAD   {cid} (seam on canned answer): {errs}")
print("selftest:", "FAILED" if failures else "all graders seen to fail what they should")
sys.exit(1 if failures else 0)
