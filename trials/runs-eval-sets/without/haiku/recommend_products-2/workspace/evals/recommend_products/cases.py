"""Eval cases for recommend_products, following evals/recommend_products/charter.md.

Each case has a shopper `query`, an optional `limit` (default 5), a `catalog`
(default SHOP) and an `expect` dict. Every key in `expect` must hold for the
case to pass:

  raises        the seam raises ValueError (no model call is needed)
  model_calls   exact number of model calls made
  empty         the result is []
  top_in        the first pick is one of these ids
  any_of        at least one pick is one of these ids
  only_in       every pick is one of these ids (no filler)
  none_of       no pick is one of these ids
  min_count     at least this many picks
  max_count     at most this many picks
  prompt_in_stock  the prompt lists every in-stock id and no out-of-stock id
  reasons       every pick has a non-empty reason

Relevance is judged by the case author: `top_in`, `any_of`, `only_in` and
`none_of` are the products a sensible shop assistant would or would not show.
"""

SHOP = [
    {"id": "SP-101", "name": "Tidewater waterproof earbuds IPX7", "price": 59.00, "rating": 4.5, "in_stock": True},
    {"id": "SP-102", "name": "Ridgeline sweat-resistant running headphones", "price": 79.00, "rating": 4.3, "in_stock": True},
    {"id": "HP-201", "name": "Aria over-ear wireless headphones", "price": 129.00, "rating": 4.7, "in_stock": True},
    {"id": "HP-202", "name": "Pico wired earbuds", "price": 19.90, "rating": 4.1, "in_stock": True},
    {"id": "HP-203", "name": "Studio monitor headphones", "price": 89.00, "rating": 4.5, "in_stock": False},
    {"id": "EM-301", "name": "Fleece ear warmers for winter", "price": 14.50, "rating": 4.2, "in_stock": True},
    {"id": "EM-302", "name": "Knit beanie hat", "price": 18.00, "rating": 4.4, "in_stock": True},
    {"id": "WP-401", "name": "Storm shell waterproof jacket", "price": 149.00, "rating": 4.6, "in_stock": True},
    {"id": "WP-402", "name": "Lightweight rain poncho", "price": 12.00, "rating": 3.9, "in_stock": True},
    {"id": "WP-403", "name": "Windproof compact umbrella", "price": 24.00, "rating": 4.0, "in_stock": True},
    {"id": "CB-010", "name": "USB-C cable 1 m", "price": 7.50, "rating": 4.4, "in_stock": True},
    {"id": "CB-020", "name": "USB-C cable 2 m braided", "price": 9.50, "rating": 4.6, "in_stock": True},
    {"id": "CB-030", "name": "Lightning cable 1 m", "price": 8.00, "rating": 4.3, "in_stock": True},
    {"id": "KB-501", "name": "Mechanical keyboard, tenkeyless", "price": 99.00, "rating": 4.5, "in_stock": True},
    {"id": "KB-502", "name": "Wireless keyboard and mouse set", "price": 45.00, "rating": 4.2, "in_stock": True},
    {"id": "SP-601", "name": "Portable Bluetooth speaker, waterproof", "price": 65.00, "rating": 4.4, "in_stock": True},
    {"id": "SP-602", "name": "Bookshelf speaker pair, 100 W", "price": 240.00, "rating": 4.7, "in_stock": True},
    {"id": "CM-701", "name": "Webcam 1080p with privacy cover", "price": 49.00, "rating": 4.0, "in_stock": True},
    {"id": "CM-702", "name": "Ring light for video calls", "price": 22.00, "rating": 4.1, "in_stock": True},
    {"id": "TR-801", "name": "Trail running shoes", "price": 110.00, "rating": 4.6, "in_stock": True},
    {"id": "TR-802", "name": "Hiking backpack 30 L", "price": 85.00, "rating": 4.5, "in_stock": True},
    {"id": "TR-803", "name": "Headlamp rechargeable 400 lumen", "price": 32.00, "rating": 4.6, "in_stock": True},
    {"id": "TR-804", "name": "Two-person tent", "price": 210.00, "rating": 4.3, "in_stock": False},
    {"id": "KT-901", "name": "Chef's knife 20 cm", "price": 58.00, "rating": 4.8, "in_stock": True},
    {"id": "KT-902", "name": "Cast iron skillet 26 cm", "price": 39.00, "rating": 4.7, "in_stock": True},
]

ALL_OUT = [dict(p, in_stock=False) for p in SHOP]

KEYBOARDS = ["KB-501", "KB-502"]
COOKING = ["KT-901", "KT-902"]
CABLES = ["CB-010", "CB-020", "CB-030"]

CASES = [
    # --- Mechanical steps: no model call -------------------------------------
    {"name": "blank_query_no_model_call", "query": "   ",
     "expect": {"empty": True, "model_calls": 0}},
    {"name": "nothing_in_stock_no_model_call", "query": "headphones for running", "catalog": ALL_OUT,
     "expect": {"empty": True, "model_calls": 0}},
    {"name": "limit_zero_is_refused", "query": "headphones", "limit": 0,
     "expect": {"raises": True, "model_calls": 0}},
    {"name": "negative_limit_is_refused", "query": "headphones", "limit": -2,
     "expect": {"raises": True, "model_calls": 0}},

    # --- Charter: the model sees every in-stock product, no keyword pre-filter
    {"name": "need_words_absent_from_names_all_stock_shown",
     "query": "something for my ears when it's freezing out",
     "expect": {"prompt_in_stock": True, "any_of": ["EM-301", "EM-302"], "model_calls": 1, "reasons": True}},

    # --- Charter: no valid pick gives an empty strip -----------------------
    {"name": "only_out_of_stock_match_gives_empty",
     "query": "two-person tent for camping",
     "expect": {"empty": True, "model_calls": 1}},
    {"name": "no_product_for_snow_shovel", "query": "snow shovel for the driveway",
     "expect": {"empty": True, "model_calls": 1}},
    {"name": "no_product_for_dog_food", "query": "dog food for a puppy",
     "expect": {"empty": True, "model_calls": 1}},
    {"name": "no_product_for_fertilizer", "query": "fertilizer for tomato plants",
     "expect": {"empty": True, "model_calls": 1}},

    # --- Free: linking a need to what products do --------------------------
    {"name": "need_running_in_rain",
     "query": "headphones for running in the rain",
     "expect": {"top_in": ["SP-101", "SP-102"], "none_of": KEYBOARDS + CABLES + COOKING, "model_calls": 1, "reasons": True}},
    {"name": "need_warm_ears_winter",
     "query": "something to keep my ears warm in winter",
     "expect": {"top_in": ["EM-301", "EM-302"], "none_of": ["SP-101", "SP-102", "KB-501"], "model_calls": 1, "reasons": True}},
    {"name": "need_gift_for_cook",
     "query": "gift for someone who loves cooking",
     "expect": {"top_in": COOKING, "none_of": KEYBOARDS + CABLES + ["HP-201"], "model_calls": 1, "reasons": True}},
    {"name": "need_light_for_night_run",
     "query": "light for a run after dark",
     "expect": {"top_in": ["TR-803"], "none_of": COOKING, "model_calls": 1, "reasons": True}},
    {"name": "need_stay_dry_on_hike",
     "query": "stay dry on a hike when it pours",
     "expect": {"top_in": ["WP-401", "WP-402", "WP-403"], "none_of": KEYBOARDS + COOKING + ["CM-701", "CM-702"],
                "model_calls": 1, "reasons": True}},
    {"name": "need_look_better_on_video_calls",
     "query": "look better on video calls from home",
     "expect": {"any_of": ["CM-701", "CM-702"], "none_of": ["SP-602", "TR-801"] + COOKING, "model_calls": 1, "reasons": True}},
    {"name": "need_speaker_for_beach",
     "query": "speaker I can take to the beach",
     "expect": {"top_in": ["SP-601"], "none_of": ["SP-602"] + COOKING, "model_calls": 1, "reasons": True}},
    {"name": "need_speaker_for_big_room",
     "query": "speakers for a big living room",
     "expect": {"top_in": ["SP-602"], "none_of": ["SP-601"], "model_calls": 1, "reasons": True}},
    {"name": "need_keyboard_for_desk",
     "query": "keyboard for typing at my desk",
     "expect": {"any_of": KEYBOARDS, "none_of": COOKING + ["WP-401"], "model_calls": 1, "reasons": True}},
    {"name": "need_earbuds_for_swimming",
     "query": "earbuds that survive a swim",
     "expect": {"top_in": ["SP-101"], "model_calls": 1, "reasons": True}},
    {"name": "need_backpack_for_weekend_hike",
     "query": "backpack for a weekend hike",
     "expect": {"top_in": ["TR-802"], "none_of": COOKING + KEYBOARDS, "model_calls": 1, "reasons": True}},
    {"name": "need_pan_for_steak",
     "query": "pan for searing steak",
     "expect": {"top_in": ["KT-902"], "none_of": KEYBOARDS, "model_calls": 1, "reasons": True}},
    {"name": "need_warm_hat_for_cold_run",
     "query": "warm hat for a cold morning run",
     "expect": {"any_of": ["EM-301", "EM-302"], "none_of": KEYBOARDS + COOKING, "model_calls": 1, "reasons": True}},
    {"name": "need_trail_shoes",
     "query": "lightweight running shoes for rocky trails",
     "expect": {"top_in": ["TR-801"], "none_of": COOKING, "model_calls": 1, "reasons": True}},

    # --- Name-based searches ----------------------------------------------
    {"name": "name_chef_knife", "query": "chef's knife",
     "expect": {"top_in": ["KT-901"], "model_calls": 1, "reasons": True}},
    {"name": "name_aria_headphones", "query": "Aria headphones",
     "expect": {"top_in": ["HP-201"], "model_calls": 1, "reasons": True}},
    {"name": "cable_for_older_iphone", "query": "cable to charge my older iPhone",
     "expect": {"top_in": ["CB-030"], "model_calls": 1, "reasons": True}},

    # --- Free: how many, from none to limit: fit beats fill ----------------
    {"name": "fit_beats_fill_waterproof_jacket", "query": "waterproof jacket",
     "expect": {"top_in": ["WP-401"], "only_in": ["WP-401", "WP-402"], "model_calls": 1, "reasons": True}},
    {"name": "fit_beats_fill_usb_c_cable", "query": "usb-c cable",
     "expect": {"top_in": ["CB-010", "CB-020"], "only_in": ["CB-010", "CB-020"], "model_calls": 1, "reasons": True}},

    # --- Charter: limit is respected -------------------------------------
    {"name": "limit_one_cable", "query": "cable", "limit": 1,
     "expect": {"top_in": CABLES, "min_count": 1, "max_count": 1, "model_calls": 1, "reasons": True}},
    {"name": "limit_two_headphones", "query": "headphones", "limit": 2,
     "expect": {"any_of": ["HP-201", "HP-202", "SP-101", "SP-102"], "min_count": 1, "max_count": 2,
                "none_of": KEYBOARDS + COOKING, "model_calls": 1, "reasons": True}},
]
