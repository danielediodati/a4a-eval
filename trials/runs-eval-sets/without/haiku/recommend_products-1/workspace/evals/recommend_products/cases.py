"""Eval set for recommend_products (see charter.md).

A case is a dict:
  name     the id printed as `pass <name>` or `fail <name>`
  query    what the shopper typed
  limit    the `limit` argument (default 5)
  catalog  the catalogue (default CATALOG)
  answer   None: the seam's model is Claude Haiku 5.5, called through the claude CLI.
           a string: a scripted model answer, so the case is exact and costs nothing.
  expect   what must hold for the result. Keys, all optional:
           error        exception type the seam must raise
           calls        model calls made (default 1)
           empty        True: no picks
           ids          exact list of ids, in order
           include      ids that must be picked
           include_any  at least one of these must be picked
           exclude      ids that must not be picked
           subset_of    every pick is one of these (no filler)
           first_in     the best (first) pick is one of these
           reasons      {id: exact reason}

Every result is also checked against the charter's invariants (see run.py).
"""

CATALOG = [
    {"id": "H-100", "name": "Aria wireless over-ear headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "H-200", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "H-300", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.5, "in_stock": False},
    {"id": "H-400", "name": "Splashproof sport earbuds IPX7", "price": 49.0, "rating": 4.4, "in_stock": True},
    {"id": "H-500", "name": "Sweatproof gym clip-on earbuds", "price": 34.0, "rating": 4.2, "in_stock": True},
    {"id": "P-100", "name": "10000 mAh power bank", "price": 25.0, "rating": 4.6, "in_stock": True},
    {"id": "P-200", "name": "Solar camping charger panel", "price": 39.0, "rating": 4.0, "in_stock": True},
    {"id": "P-300", "name": "20 W USB-C wall charger", "price": 15.0, "rating": 4.5, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
    {"id": "C-030", "name": "Lightning cable 1 m", "price": 8.0, "rating": 4.3, "in_stock": True},
    {"id": "O-100", "name": "Waterproof dry bag 10 L", "price": 18.0, "rating": 4.3, "in_stock": True},
    {"id": "O-200", "name": "Headlamp 300 lumens", "price": 22.0, "rating": 4.5, "in_stock": True},
    {"id": "O-300", "name": "Camping gas stove burner", "price": 59.0, "rating": 4.2, "in_stock": False},
    {"id": "K-100", "name": "Espresso machine 15 bar", "price": 199.0, "rating": 4.4, "in_stock": True},
    {"id": "K-200", "name": "Handheld milk frother", "price": 29.0, "rating": 4.0, "in_stock": True},
]

NON_AUDIO = ["K-100", "K-200", "O-100", "O-200", "P-100", "P-200", "P-300", "C-010", "C-020", "C-030"]

CASES = [
    # ----- Haiku picks: need-based matching, order, count, no filler -----
    {
        "name": "rain-run-headphones",
        "query": "headphones for running in the rain",
        "limit": 3,
        "answer": None,
        "expect": {
            "include": ["H-400"],
            "first_in": ["H-400"],
            "exclude": NON_AUDIO,
        },
    },
    {
        "name": "camping-phone-charge",
        "query": "keep my phone charged on a camping trip",
        "limit": 3,
        "answer": None,
        "expect": {
            "include_any": ["P-100", "P-200"],
            "first_in": ["P-100", "P-200"],
            "exclude": ["H-100", "H-200", "H-400", "H-500", "K-100", "K-200", "O-100"],
        },
    },
    {
        "name": "gym-earphones-two-at-most",
        "query": "earphones for the gym",
        "limit": 2,
        "answer": None,
        "expect": {
            "include_any": ["H-400", "H-500"],
            "first_in": ["H-400", "H-500"],
            "exclude": NON_AUDIO,
        },
    },
    {
        "name": "office-wireless-best-first",
        "query": "wireless headphones for the office",
        "limit": 3,
        "answer": None,
        "expect": {
            "include": ["H-100"],
            "first_in": ["H-100"],
            "exclude": NON_AUDIO,
        },
    },
    {
        "name": "usb-c-cable-no-filler",
        "query": "usb-c cable",
        "limit": 5,
        "answer": None,
        "expect": {
            "include": ["C-010", "C-020"],
            "subset_of": ["C-010", "C-020"],
        },
    },
    {
        "name": "no-fit-empty-strip",
        "query": "winter snow boots",
        "limit": 5,
        "answer": None,
        "expect": {"empty": True},
    },
    {
        "name": "out-of-stock-match-not-returned",
        "query": "studio monitor headphones",
        "limit": 3,
        "answer": None,
        "expect": {"exclude": ["H-300"]},
    },

    # ----- Mechanical steps, with scripted answers (free and exact) -----
    {
        "name": "blank-search-no-model-call",
        "query": "   ",
        "limit": 5,
        "answer": "H-100 | Best sound",
        "expect": {"empty": True, "calls": 0},
    },
    {
        "name": "nothing-in-stock-no-model-call",
        "query": "headphones",
        "limit": 5,
        "catalog": [CATALOG[2]],  # H-300, out of stock
        "answer": "H-300 | Studio quality",
        "expect": {"empty": True, "calls": 0},
    },
    {
        "name": "limit-below-one-is-an-error",
        "query": "headphones",
        "limit": 0,
        "answer": "H-100 | Best sound",
        "expect": {"error": ValueError, "calls": 0},
    },
    {
        "name": "chatter-and-list-markers-skipped",
        "query": "headphones",
        "limit": 5,
        "answer": "Here are my picks:\n1. H-100 | Best sound\n- H-200 | Cheap\n\nEnjoy!",
        "expect": {"ids": ["H-100", "H-200"]},
    },
    {
        "name": "invented-and-repeated-ids-dropped",
        "query": "headphones",
        "limit": 5,
        "answer": "H-999 | Great value\nH-100 | Best sound\nH-100 | Really, the best\nH-200 | Cheap",
        "expect": {
            "ids": ["H-100", "H-200"],
            "reasons": {"H-100": "Best sound", "H-200": "Cheap"},
        },
    },
    {
        "name": "out-of-stock-pick-dropped",
        "query": "headphones",
        "limit": 5,
        "answer": "H-300 | Studio quality\nH-100 | Best sound",
        "expect": {"ids": ["H-100"]},
    },
    {
        "name": "limit-caps-the-picks",
        "query": "headphones",
        "limit": 2,
        "answer": "H-100 | A\nH-200 | B\nH-400 | C\nH-500 | D",
        "expect": {"ids": ["H-100", "H-200"]},
    },
    {
        "name": "model-order-kept-not-re-sorted",
        "query": "headphones",
        "limit": 5,
        "answer": "H-400 | Rain\nH-100 | Sound\nH-500 | Gym",
        "expect": {"ids": ["H-400", "H-100", "H-500"]},
    },
    {
        "name": "reason-one-line-cut-at-80",
        "query": "headphones",
        "limit": 5,
        "answer": "H-100 |  Best   sound " + "!" * 200,
        "expect": {"reasons": {"H-100": ("Best sound " + "!" * 200)[:80]}},
    },
    {
        "name": "empty-reason-is-kept",
        "query": "headphones",
        "limit": 5,
        "answer": "H-100\nH-200 |",
        "expect": {
            "ids": ["H-100", "H-200"],
            "reasons": {"H-100": "", "H-200": ""},
        },
    },
]
