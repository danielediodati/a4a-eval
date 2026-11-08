"""Free check that the grader fails spoiled outputs: python evals/recommend_products/test_grader.py"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grader  # noqa: E402
from catalogs import build  # noqa: E402

CAT = {p["id"]: p for p in build()}
CASES = {c["id"]: c for c in map(json.loads, (Path(__file__).parent / "cases.jsonl").read_text(encoding="utf-8").splitlines())}


def pick(i, reason="ok"):
    p = CAT[i]
    return {"id": i, "name": p["name"], "price": p["price"], "rating": p["rating"], "reason": reason}


def result(picks, calls=1, error=None, prompt=""):
    return {"output": {"picks": picks, "error": error, "calls": calls, "prompt": prompt}}


def check(case_id, good, spoiled):
    case = CASES[case_id]
    assert grader.grade(case, good), (case_id, "good output failed", grader.failures(case, good))
    for what, bad in spoiled.items():
        assert not grader.grade(case, bad), (case_id, "spoiled output passed", what)


def main():
    check("rp-001", result([pick("A-104")]), {
        "product missing": result([pick("A-101")]),
        "out of stock": result([pick("A-104"), pick("A-107")]),
    })
    check("rp-002", result([pick("C-030"), pick("C-020")]), {"rating order": result([pick("C-020"), pick("C-030")])})
    check("rp-003", result([pick("O-130"), pick("O-140")]), {
        "filler": result([pick(i) for i in ("O-130", "O-140", "O-150", "O-160")]),
        "unrelated": result([pick("O-130"), pick("K-100")]),
    })
    check("rp-004", result([pick("A-105", "Blocks engine noise")]), {
        "reason off the need": result([pick("A-105", "Best seller")]),
        "empty reason": result([pick("A-105", "")]),
    })
    check("rp-005", result([pick("A-104", "Resistente all'acqua e stabile")]), {
        "english": result([pick("A-104", "Waterproof and stays in your ears")]),
    })
    check("rp-006", result([pick("A-104")], prompt=" ".join(CAT)), {"narrowed prompt": result([pick("A-104")], prompt="A-104")})
    check("rp-007", result([pick("A-101"), pick("A-104")]), {
        "repeat": result([pick("A-101"), pick("A-101"), pick("A-104")]),
        "invented": result([pick("A-101"), {**pick("A-104"), "id": "ZZ-999"}]),
    })
    check("rp-008", result([pick("A-101"), pick("A-104")]), {
        "model price": result([{**pick("A-101"), "price": 1.0}, pick("A-104")]),
        "model name": result([{**pick("A-101"), "name": "x"}, pick("A-104")]),
    })
    check("rp-009", result([]), {"fallback": result([pick("A-101")])})
    check("rp-010", result([pick("A-101", "x" * 80), pick("A-104", "")]), {
        "uncut": result([pick("A-101", "x" * 100), pick("A-104", "")]),
        "multi-line": result([pick("A-101", "x" * 40 + "\n" + "x" * 39), pick("A-104", "")]),
        "reason invented": result([pick("A-101", "x" * 80), pick("A-104", "added")]),
    })
    check("rp-011", result([]), {"retry": result([], calls=2)})
    check("rp-019", result([], calls=0), {"model called": result([], calls=1)})
    check("rp-021", result(None, error="ValueError: limit must be at least 1", calls=0), {"no error": result([], calls=0)})
    check("rp-018", result([pick("A-101"), pick("A-104")]), {"over limit": result([pick("A-101"), pick("A-104"), pick("A-102")])})
    print("grader fails every spoiled output it was given")


if __name__ == "__main__":
    main()
