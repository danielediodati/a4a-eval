"""Grader for recommend_products: deterministic checks against the catalogue and the case's expected answer.

Checked for every case: the picks are real, in-stock, unique and within `limit`; name, price and rating
match the catalogue; each reason is one line of at most 80 characters; the number of model calls is as
expected. Checked per case by its `expected`: the count of picks, which ids may or must be picked, and
which pick comes first. The wording and language of a reason are not scored: the charter leaves them free.
"""

import json
from pathlib import Path

CATALOGS = json.loads((Path(__file__).resolve().parent / "catalog.json").read_text(encoding="utf-8"))
MAX_REASON_CHARS = 80
PICK_FIELDS = {"id", "name", "price", "rating", "reason"}


def problems(case: dict, result: dict) -> list[str]:
    """Every way the output breaks the charter or the case's expected answer. Empty when it passes."""
    expected = case["expected"]
    output = result.get("output")
    found = []
    if result.get("calls") != expected["calls"]:
        found.append(f"model calls {result.get('calls')}, expected {expected['calls']}")
    if "error" in expected:
        if not (isinstance(output, dict) and output.get("error") == expected["error"]):
            found.append(f"expected error {expected['error']}, got {str(output)[:120]}")
        return found
    if not isinstance(output, list):
        return found + [f"output is not a list: {str(output)[:120]}"]

    limit = case["input"].get("limit", 5)
    live = {p["id"]: p for p in CATALOGS[case["input"]["catalog"]] if p["in_stock"]}
    if len(output) > limit:
        found.append(f"{len(output)} picks, more than the limit {limit}")
    ids = []
    for pick in output:
        if not isinstance(pick, dict) or set(pick) != PICK_FIELDS:
            found.append(f"pick has the wrong fields: {str(pick)[:120]}")
            continue
        ids.append(pick["id"])
        product = live.get(pick["id"])
        if product is None:
            found.append(f"{pick['id']} is not a real in-stock product of this catalogue")
            continue
        for field in ("name", "price", "rating"):
            if pick[field] != product[field]:
                found.append(f"{pick['id']} {field} {pick[field]!r}, catalogue says {product[field]!r}")
        reason = pick["reason"]
        if not isinstance(reason, str) or len(reason) > MAX_REASON_CHARS or "\n" in reason:
            found.append(f"{pick['id']} reason is not one line of at most {MAX_REASON_CHARS} characters")
    for dupe in sorted({i for i in ids if ids.count(i) > 1}):
        found.append(f"{dupe} picked more than once")

    low, high = expected.get("count", [0, limit])
    if not low <= len(output) <= high:
        found.append(f"{len(output)} picks, expected {low} to {high}")
    if "include_any" in expected and not set(ids) & set(expected["include_any"]):
        found.append(f"none of {expected['include_any']} picked, picked {ids}")
    banned = sorted(set(ids) & set(expected.get("exclude", [])))
    if banned:
        found.append(f"picked what it should not: {banned}")
    if "first_in" in expected and not (ids and ids[0] in expected["first_in"]):
        found.append(f"first pick {ids[:1]}, expected one of {expected['first_in']}")
    return found


def grade(case: dict, result: dict) -> bool:
    return not problems(case, result)
