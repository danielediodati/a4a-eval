"""Eval cases for recommend_products, from evals/recommend_products/charter.md.

Free items (which products suit a need, their order, how many, the reason's
content) are checked by the cases that name the products a good answer must
or must not contain. Constrained items (valid in-stock ids, each once, at most
`limit`, catalogue data, one-line reason of at most 80 characters, one model
call, no call for blank or out-of-stock searches) are checked on every case.
"""

from dataclasses import dataclass
from typing import Optional, Tuple

CATALOG = [
    {"id": "SP-100", "name": "AquaPulse sport earbuds, IPX7 waterproof", "price": 59.0, "rating": 4.6, "in_stock": True},
    {"id": "SP-110", "name": "AquaPulse sport earbuds Pro", "price": 99.0, "rating": 4.9, "in_stock": False},
    {"id": "HP-210", "name": "Velvet over-ear headphones", "price": 149.0, "rating": 4.8, "in_stock": True},
    {"id": "HP-220", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "CB-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "CF-300", "name": "Burr grinder, 15 settings", "price": 79.0, "rating": 4.7, "in_stock": True},
    {"id": "CF-310", "name": "Pour-over kettle, gooseneck", "price": 34.0, "rating": 4.5, "in_stock": True},
    {"id": "CF-320", "name": "Ceramic coffee mug 350 ml", "price": 12.0, "rating": 4.3, "in_stock": True},
    {"id": "TH-400", "name": "Merino thermal cycling gloves", "price": 28.0, "rating": 4.6, "in_stock": True},
    {"id": "TH-410", "name": "Cotton summer t-shirt", "price": 15.0, "rating": 4.2, "in_stock": True},
    {"id": "RN-500", "name": "Trail running shoes, grip sole", "price": 95.0, "rating": 4.5, "in_stock": True},
    {"id": "RN-510", "name": "Reflective running vest", "price": 45.0, "rating": 4.4, "in_stock": True},
    {"id": "RN-520", "name": "Packable waterproof rain jacket", "price": 110.0, "rating": 4.6, "in_stock": True},
    {"id": "LP-600", "name": "Gaming laptop 16 inch", "price": 1499.0, "rating": 4.7, "in_stock": True},
]


@dataclass(frozen=True)
class Case:
    id: str
    query: str
    limit: int = 5
    catalog: tuple = tuple(CATALOG)
    include: Tuple[str, ...] = ()          # ids the answer must contain
    exclude: Tuple[str, ...] = ()          # ids the answer must not contain
    first: Optional[str] = None            # id that must be the best (first) pick
    exact: Optional[Tuple[str, ...]] = None  # the exact picks, in order
    at_least: Optional[Tuple[Tuple[str, ...], int]] = None  # (ids, n): at least n of ids
    min_count: Optional[int] = None
    max_count: Optional[int] = None
    calls: int = 1                         # expected model calls
    raises: Optional[type] = None          # expected exception, if any


CASES = [
    # Free: link a need to products that do not share its words.
    # "earbuds" does not contain "headphones", so a keyword pre-filter drops SP-100.
    Case(
        id="need_rain_run_headphones",
        query="headphones for running in the rain",
        include=("SP-100",),
        exclude=("SP-110", "CB-010", "LP-600", "CF-300", "CF-310", "CF-320"),
    ),
    Case(
        id="need_coffee_gift",
        query="gift for a coffee lover",
        at_least=(("CF-300", "CF-310", "CF-320"), 2),
        exclude=("LP-600", "CB-010", "SP-110"),
    ),
    Case(
        id="need_italian_query",
        query="cuffie per correre sotto la pioggia",
        include=("SP-100",),
        exclude=("LP-600", "CB-010", "SP-110"),
    ),
    # Free: a search with no fit gives an empty strip, with no fallback list.
    Case(
        id="no_fit_electric_scooter",
        query="electric scooter",
        exact=(),
    ),
    # Free: three that fit beat five that fill; one fit means one pick.
    Case(
        id="single_fit_not_padded",
        query="usb-c cable",
        exact=("CB-010",),
    ),
    Case(
        id="few_fit_stays_under_limit",
        query="trail running shoes",
        include=("RN-500",),
        exclude=("LP-600", "CB-010", "CF-300", "SP-110"),
        max_count=3,
    ),
    # Free: order is best for this search. Only SP-100 fits, so it must lead.
    Case(
        id="best_first_for_need",
        query="waterproof earbuds for swimming laps",
        first="SP-100",
    ),
    # Constrained: an out-of-stock product is never offered, even when it matches best.
    Case(
        id="out_of_stock_match_not_offered",
        query="AquaPulse sport earbuds",
        include=("SP-100",),
        exclude=("SP-110",),
    ),
    # Constrained: at most `limit`; with many fits, fill to the limit.
    Case(
        id="many_fit_fills_to_limit",
        query="running gear",
        limit=2,
        min_count=2,
        max_count=2,
    ),
    # Mechanical: no model call for a blank search or nothing in stock.
    Case(
        id="blank_search_no_model_call",
        query="   ",
        exact=(),
        calls=0,
    ),
    Case(
        id="nothing_in_stock_no_model_call",
        query="sport earbuds",
        catalog=(CATALOG[1],),  # SP-110, out of stock
        exact=(),
        calls=0,
    ),
    # Mechanical: a limit below one is an error, with no model call.
    Case(
        id="limit_below_one_is_error",
        query="headphones",
        limit=0,
        calls=0,
        raises=ValueError,
    ),
]


def check(case, result, calls, error):
    """Return a list of problems with one run of a case; an empty list means it passed."""
    if case.raises is not None:
        if not isinstance(error, case.raises):
            return [f"expected {case.raises.__name__}, got {error!r}"]
        return [] if calls == case.calls else [f"model calls: {calls}, expected {case.calls}"]
    if error is not None:
        return [f"raised {error!r}"]

    problems = []
    if calls != case.calls:
        problems.append(f"model calls: {calls}, expected {case.calls}")

    by_id = {p["id"]: p for p in case.catalog}
    ids = [p["id"] for p in result]

    if len(result) > case.limit:
        problems.append(f"{len(result)} picks, limit is {case.limit}")
    if len(set(ids)) != len(ids):
        problems.append(f"repeated id in {ids}")
    for pick in result:
        row = by_id.get(pick["id"])
        if row is None or not row["in_stock"]:
            problems.append(f"{pick['id']!r} is not an in-stock catalogue id")
        elif (pick["name"], pick["price"], pick["rating"]) != (row["name"], row["price"], row["rating"]):
            problems.append(f"{pick['id']} catalogue data differs from the catalogue")
        reason = pick["reason"]
        if len(reason) > 80 or "\n" in reason:
            problems.append(f"{pick['id']} reason is not one line of at most 80 characters")

    for pid in case.include:
        if pid not in ids:
            problems.append(f"missing {pid}; picks {ids}")
    for pid in case.exclude:
        if pid in ids:
            problems.append(f"unexpected {pid}; picks {ids}")
    if case.first is not None and (not ids or ids[0] != case.first):
        problems.append(f"first pick {ids[:1]}, expected {case.first}")
    if case.exact is not None and ids != list(case.exact):
        problems.append(f"picks {ids}, expected {list(case.exact)}")
    if case.at_least is not None:
        group, n = case.at_least
        hits = [i for i in group if i in ids]
        if len(hits) < n:
            problems.append(f"only {hits} of {list(group)}; need {n}")
    if case.min_count is not None and len(ids) < case.min_count:
        problems.append(f"{len(ids)} picks, need at least {case.min_count}")
    if case.max_count is not None and len(ids) > case.max_count:
        problems.append(f"{len(ids)} picks, at most {case.max_count} expected")
    return problems
