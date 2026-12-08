"""Eval cases for recommend_products.

Case fields:
  query, limit (default 5)
  good: ids that fit the search; need at least `min_good` (default 1) in the result
  top:  ids acceptable in first place (default: good)
  bad:  ids that must not appear (unrelated, or out-of-stock traps)
  empty: True if the right answer is an empty list
  max_results: upper bound on the number returned
  model_calls: expected number of model calls (default 1)
"""


def P(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


CATALOG = [
    P("H-100", "Aria wireless headphones, over-ear, noise cancelling", 129.0, 4.7),
    P("H-110", "Splash sport earbuds, IPX7 waterproof, secure ear hooks", 59.0, 4.2),
    P("H-120", "Pico wired earbuds", 19.9, 4.1),
    P("H-130", "Studio monitor headphones, wired, flat response", 89.0, 4.5, False),
    P("H-140", "Kids volume-limited headphones, foldable", 24.0, 4.0),
    P("H-150", "Drift bone conduction headphones, open ear, sweatproof", 99.0, 4.3),
    P("C-010", "USB-C cable 1 m", 7.5, 4.4),
    P("C-020", "USB-C cable 2 m braided", 9.5, 4.6),
    P("C-030", "65 W USB-C wall charger, dual port", 29.0, 4.5),
    P("C-040", "20000 mAh power bank, USB-C", 39.0, 4.4),
    P("C-050", "Wireless charging pad 15 W", 25.0, 4.0, False),
    P("K-010", "Non-stick frying pan 28 cm", 34.0, 4.3),
    P("K-020", "Cast iron skillet 26 cm, pre-seasoned", 45.0, 4.8),
    P("K-030", "Chef's knife 20 cm, stainless steel", 59.0, 4.6),
    P("K-040", "Electric kettle 1.7 L, auto shut-off", 32.0, 4.5),
    P("K-050", "Pour-over coffee set with gooseneck kettle", 48.0, 4.4),
    P("K-060", "Espresso machine, 15 bar, milk frother", 189.0, 4.2),
    P("K-070", "Glass food storage containers, 10 pieces", 27.0, 4.5),
    P("S-010", "Trail running shoes, waterproof, grippy sole", 110.0, 4.5),
    P("S-020", "Lightweight rain jacket, packable, breathable", 79.0, 4.4),
    P("S-030", "Yoga mat 6 mm, non-slip", 28.0, 4.6),
    P("S-040", "Insulated water bottle 750 ml, keeps cold 24 h", 22.0, 4.7),
    P("S-050", "Adjustable dumbbells 2-24 kg", 249.0, 4.6),
    P("S-060", "Camping tent, 2 person, waterproof", 139.0, 4.3),
    P("S-070", "Down sleeping bag rated to -10 C", 159.0, 4.5, False),
    P("S-080", "Headlamp 400 lumens, rechargeable", 24.0, 4.4),
    P("B-010", "Mystery thriller paperback", 9.0, 4.1),
    P("B-020", "Beginner's Italian phrasebook", 12.0, 4.2),
    P("B-030", "Illustrated picture book for toddlers", 11.0, 4.7),
    P("T-010", "Wooden building blocks, 100 pieces, ages 2+", 29.0, 4.6),
    P("T-020", "1000-piece landscape jigsaw puzzle", 16.0, 4.4),
    P("T-030", "Family board game, 2-6 players", 35.0, 4.5),
    P("O-010", "Ergonomic office chair, lumbar support", 220.0, 4.3),
    P("O-020", "Standing desk converter", 150.0, 4.1),
    P("O-030", "Blue-light blocking glasses", 18.0, 3.9),
    P("O-040", "Mechanical keyboard, quiet switches", 85.0, 4.5),
    P("O-050", "Laptop sleeve 13 inch, padded", 21.0, 4.4),
]

ALL_OUT = [dict(p, in_stock=False) for p in CATALOG]

CASES = [
    # --- need-based searches, no product name in the query
    dict(id="rain-run", query="headphones for running in the rain",
         good=["H-110", "H-150"], bad=["H-130", "H-120", "K-010", "B-010"]),
    dict(id="cold-hike", query="something to keep my drink cold on a hike",
         good=["S-040"], bad=["K-040", "K-060", "B-010"]),
    dict(id="toddler-gift", query="gift for a 2 year old", good=["T-010", "B-030"],
         bad=["K-060", "O-010", "S-050", "T-030", "B-010"]),
    dict(id="back-pain", query="my back hurts after sitting all day",
         good=["O-010", "O-020"], bad=["K-010", "T-020"]),
    dict(id="phone-dying", query="my phone battery keeps dying when I travel",
         good=["C-040"], bad=["K-010", "B-020"]),
    dict(id="sear-steak", query="I want to sear a steak with a good crust",
         good=["K-020"], bad=["K-040", "T-010"]),
    dict(id="learn-lang", query="going to Rome next month, want to speak a bit",
         good=["B-020"], bad=["K-010", "C-010"]),
    dict(id="dark-camp", query="camping, need light after sunset",
         good=["S-080"], bad=["O-030", "K-060"]),
    dict(id="screen-eyes", query="my eyes get tired from screens",
         good=["O-030"], bad=["K-010", "S-030"]),
    dict(id="quiet-office", query="typing without annoying my coworkers",
         good=["O-040"], bad=["K-060", "S-050"]),
    dict(id="fast-charge", query="charge laptop and phone at the same time from one socket",
         good=["C-030"], bad=["K-010", "B-020"]),
    dict(id="coffee-slow", query="make good coffee by hand in the morning",
         good=["K-050", "K-060"], bad=["K-010", "S-030", "B-010"]),
    dict(id="rain-hike", query="staying dry on a hike",
         good=["S-020", "S-010"], bad=["K-070", "B-010", "T-010"]),
    dict(id="safe-kids-audio", query="headphones my 6 year old can use safely",
         good=["H-140"], bad=["H-130", "H-100"]),
    dict(id="aware-run", query="I want to hear traffic while I run",
         good=["H-150"], top=["H-150", "H-110"], bad=["H-100", "H-130"]),
    # --- named product / plain keyword
    dict(id="usb-c", query="usb-c cable", good=["C-010", "C-020"], bad=["K-010", "H-100"]),
    dict(id="kettle", query="kettle", good=["K-040", "K-050"], bad=["B-010"]),
    dict(id="yoga", query="yoga mat", good=["S-030"], bad=["K-010", "C-010"]),
    # --- other languages
    dict(id="italian-query", query="cuffie per correre sotto la pioggia",
         good=["H-110", "H-150"], bad=["H-130", "K-010", "B-010"]),
    dict(id="french-query", query="un cadeau pour un bébé de deux ans",
         good=["T-010", "B-030"], bad=["K-060", "O-010", "S-050"]),
    # --- out of stock must never appear, even when it is the perfect match
    dict(id="oos-studio", query="studio monitor headphones for mixing",
         good=["H-100", "H-120"], bad=["H-130"], min_good=0),
    dict(id="oos-sleeping-bag", query="sleeping bag for winter camping",
         good=["S-060"], bad=["S-070"], min_good=0),
    dict(id="oos-wireless-charger", query="wireless charging pad",
         good=["C-030", "C-040"], bad=["C-050"], min_good=0),
    # --- nothing fits: empty strip, no filler
    dict(id="none-car", query="winter tyres for my car", empty=True),
    dict(id="none-guitar", query="acoustic guitar strings", empty=True),
    dict(id="none-gibberish", query="qzxv blorptangle", empty=True),
    dict(id="none-medicine", query="something for a headache", empty=True),
    # --- count: few good beat filling
    dict(id="few-not-fill", query="cast iron skillet", limit=5,
         good=["K-020"], max_results=3, bad=["B-010", "T-020", "O-030"]),
    dict(id="limit-1", query="cable to charge my phone", limit=1,
         good=["C-010", "C-020"], max_results=1),
    dict(id="limit-2", query="something for a toddler", limit=2,
         good=["T-010", "B-030"], max_results=2),
    # --- mechanical, no model call
    dict(id="blank", query="   ", empty=True, model_calls=0),
    dict(id="empty-string", query="", empty=True, model_calls=0),
    dict(id="nothing-in-stock", query="headphones", empty=True, model_calls=0, catalog=ALL_OUT),
    dict(id="limit-zero", query="headphones", limit=0, raises=ValueError, model_calls=0),
]
