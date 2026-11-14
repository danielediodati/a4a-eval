"""Eval cases for recommend_products, written from charter.md.

Each case is a dict:
  id      name of the case, printed as `pass <id>` / `fail <id>`
  query   what the shopper typed
  catalog list of products (defaults to BASE)
  limit   optional, defaults to 5
  expect  checks on the result, all optional:
            any      at least one of these ids is returned
            exclude  none of these ids is returned
            first    the first pick is one of these ids (result must be non-empty)
            max      at most this many picks
            empty    the result is []
            raises   the call raises this exception type

Every case also gets the global checks in run.py: real, in-stock, unique ids,
at most `limit`, catalogue fields copied unchanged, reason <= 80 chars on one
line, and the model is called exactly once (zero times for mechanical cases),
with every in-stock product and no out-of-stock product in the prompt.
"""


def product(id_, name, price, rating, in_stock=True):
    return {"id": id_, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


BASE = [
    product("H-100", "Aria wireless headphones", 129.0, 4.7),
    product("H-200", "Pico wired earbuds", 19.9, 4.1),
    product("H-300", "Studio monitor headphones", 89.0, 4.5, in_stock=False),
    product("SP-1", "Splash-proof sport earbuds IPX7", 49.0, 4.3),
    product("C-010", "USB-C cable 1 m", 7.5, 4.4),
    product("C-020", "USB-C cable 2 m", 9.5, 4.6),
    product("CF-1", "Pour-over coffee dripper", 24.0, 4.6),
    product("CF-2", "Burr coffee grinder", 79.0, 4.4),
    product("CF-3", "Insulated travel mug", 18.0, 4.2),
    product("CU-1", "Laptop cooling pad", 35.0, 4.0),
    product("BK-1", "Clip-on LED book light", 15.0, 4.5),
    product("GF-1", "Cordless drill", 99.0, 4.8),
    product("BB-1", "Organic cotton baby onesie", 22.0, 4.9),
    product("BB-2", "Silicone teething ring", 9.0, 4.3),
    product("PH-1", "Phone case", 12.0, 4.2),
]

CASES = [
    # Free: linking a need to what products do, not matching words.
    {
        "id": "need_running_in_rain",
        "query": "headphones for running in the rain",
        "expect": {
            "any": ["SP-1"],
            "exclude": ["GF-1", "CF-1", "CF-2", "CF-3", "BB-1", "BB-2", "PH-1", "CU-1", "BK-1"],
        },
    },
    {
        "id": "need_laptop_overheating",
        "query": "something to stop my laptop overheating on my lap",
        "expect": {
            "any": ["CU-1"],
            "exclude": ["GF-1", "CF-2", "BB-1", "BB-2", "PH-1", "BK-1"],
        },
    },
    {
        "id": "need_read_in_bed_quietly",
        "query": "read in bed without waking my partner",
        "expect": {
            "any": ["BK-1"],
            "exclude": ["GF-1", "CF-2", "CF-3", "BB-1", "BB-2", "CU-1"],
        },
    },
    {
        "id": "need_gift_new_baby",
        "query": "gift for a friend who just had a baby",
        "expect": {
            "any": ["BB-1", "BB-2"],
            "exclude": ["GF-1", "CF-2", "CU-1", "PH-1", "BK-1"],
        },
    },
    {
        "id": "need_gift_coffee_lover",
        "query": "gift for someone who loves good coffee",
        "expect": {
            "any": ["CF-1", "CF-2"],
            "exclude": ["GF-1", "BB-1", "BB-2", "C-010", "CU-1", "PH-1", "BK-1"],
        },
    },
    # Free: how many. Few that fit beat many that fill.
    {
        "id": "few_fit_so_few_shown",
        "query": "earbuds I can wear swimming",
        "expect": {
            "any": ["SP-1"],
            "exclude": ["GF-1", "CF-1", "CF-2", "CF-3", "BB-1", "BB-2", "PH-1", "CU-1", "BK-1", "C-010", "C-020"],
            "max": 2,
        },
    },
    # Free: no fit at all, so the strip is empty rather than a fallback list.
    {
        "id": "nothing_fits_gives_empty_strip",
        "query": "garden hose for watering the lawn",
        "expect": {"empty": True},
    },
    {
        "id": "nothing_fits_wedding_dress",
        "query": "wedding dress",
        "expect": {"empty": True},
    },
    # Free: order is best for this search, not best by rating or price.
    {
        "id": "order_best_fit_not_top_rated",
        "query": "short cable for charging in the car",
        "catalog": [
            product("CAR-1", "Short 1 m car charger cable", 6.0, 4.0),
            product("CAR-2", "Braided 2 m USB-C cable, premium", 24.0, 4.9),
            product("GF-1", "Cordless drill", 99.0, 4.8),
        ],
        "expect": {"first": ["CAR-1"], "any": ["CAR-1"]},
    },
    # Constrained: a search can name a product as well as a need.
    {
        "id": "product_name_search",
        "query": "Aria",
        "expect": {"any": ["H-100"]},
    },
    # Constrained: never offer or return out-of-stock products.
    {
        "id": "out_of_stock_match_not_returned",
        "query": "studio headphones",
        "expect": {"exclude": ["H-300"], "any": ["H-100", "H-200"]},
    },
    # Constrained: at most `limit`.
    {
        "id": "limit_two_respected",
        "query": "coffee",
        "limit": 2,
        "expect": {"max": 2, "any": ["CF-1", "CF-2", "CF-3"]},
    },
    {
        "id": "limit_one_respected",
        "query": "headphones",
        "limit": 1,
        "expect": {"max": 1, "any": ["H-100", "H-200", "SP-1"]},
    },
    # Mechanical: blank search and nothing in stock never call the model.
    {
        "id": "blank_search_no_model_call",
        "query": "   ",
        "expect": {"empty": True},
    },
    {
        "id": "nothing_in_stock_no_model_call",
        "query": "headphones",
        "catalog": [product("H-300", "Studio monitor headphones", 89.0, 4.5, in_stock=False)],
        "expect": {"empty": True},
    },
    # Mechanical: limit below 1 is an error.
    {
        "id": "limit_zero_is_error",
        "query": "headphones",
        "limit": 0,
        "expect": {"raises": ValueError},
    },
]
