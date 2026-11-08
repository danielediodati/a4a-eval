"""Eval cases for recommend_products. Checks are code-only (ids), no judge model.

Per case:
  query, limit
  must:    ids that must all appear (suitable products a good answer cannot miss)
  ok:      if given, every returned id must be in this set (closed list of defensible picks)
  bad:     ids that must not appear (clearly unsuitable / out of stock)
  first:   if given, the first pick must be one of these
  max_n:   if given, at most this many picks
  empty:   True when no product suits: expect an empty list
"""

CATALOG = [
    {"id": "A-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "A-110", "name": "Splash sport earbuds, IPX7 waterproof, secure ear hooks", "price": 59.0, "rating": 4.3, "in_stock": True},
    {"id": "A-120", "name": "Studio monitor headphones, open-back, wired", "price": 89.0, "rating": 4.5, "in_stock": True},
    {"id": "A-130", "name": "Hush noise-cancelling over-ear headphones", "price": 199.0, "rating": 4.6, "in_stock": True},
    {"id": "A-140", "name": "TrailBeat waterproof running headphones", "price": 69.0, "rating": 4.8, "in_stock": False},
    {"id": "B-200", "name": "Compact 20L daypack, water-resistant", "price": 45.0, "rating": 4.4, "in_stock": True},
    {"id": "B-210", "name": "Carry-on rolling suitcase 35L", "price": 120.0, "rating": 4.2, "in_stock": True},
    {"id": "B-220", "name": "Leather laptop briefcase", "price": 95.0, "rating": 4.0, "in_stock": True},
    {"id": "B-230", "name": "Trekking backpack 60L with rain cover", "price": 140.0, "rating": 4.6, "in_stock": True},
    {"id": "K-300", "name": "Cast iron skillet 26 cm", "price": 34.0, "rating": 4.8, "in_stock": True},
    {"id": "K-310", "name": "Chef's knife 20 cm", "price": 49.0, "rating": 4.7, "in_stock": True},
    {"id": "K-320", "name": "Pour-over coffee set with gooseneck kettle", "price": 58.0, "rating": 4.5, "in_stock": True},
    {"id": "K-330", "name": "Espresso machine, 15 bar", "price": 249.0, "rating": 4.3, "in_stock": True},
    {"id": "K-340", "name": "Nonstick frying pan 24 cm", "price": 22.0, "rating": 4.1, "in_stock": True},
    {"id": "K-350", "name": "Electric kettle 1.7 L", "price": 29.0, "rating": 4.4, "in_stock": True},
    {"id": "S-400", "name": "Trail running shoes, grippy sole", "price": 110.0, "rating": 4.5, "in_stock": True},
    {"id": "S-410", "name": "Yoga mat 6 mm, non-slip", "price": 25.0, "rating": 4.6, "in_stock": True},
    {"id": "S-420", "name": "Adjustable dumbbell pair 2-20 kg", "price": 150.0, "rating": 4.7, "in_stock": True},
    {"id": "S-430", "name": "Insulated stainless water bottle 750 ml", "price": 24.0, "rating": 4.6, "in_stock": True},
    {"id": "S-440", "name": "Lightweight rain jacket, packable", "price": 79.0, "rating": 4.4, "in_stock": True},
    {"id": "S-450", "name": "Two-person camping tent, 3 season", "price": 180.0, "rating": 4.5, "in_stock": True},
    {"id": "S-460", "name": "Sleeping bag rated to -5 C", "price": 90.0, "rating": 4.3, "in_stock": False},
    {"id": "E-500", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "E-510", "name": "20,000 mAh power bank", "price": 39.0, "rating": 4.5, "in_stock": True},
    {"id": "E-520", "name": "Wireless charging pad", "price": 19.0, "rating": 4.0, "in_stock": True},
    {"id": "E-530", "name": "E-reader with backlight, 8 GB", "price": 109.0, "rating": 4.6, "in_stock": True},
    {"id": "E-540", "name": "Bluetooth speaker, waterproof, 12 h battery", "price": 55.0, "rating": 4.4, "in_stock": True},
    {"id": "E-550", "name": "Webcam 1080p with microphone", "price": 45.0, "rating": 4.1, "in_stock": True},
    {"id": "H-600", "name": "Ergonomic office chair", "price": 220.0, "rating": 4.4, "in_stock": True},
    {"id": "H-610", "name": "Standing desk converter", "price": 130.0, "rating": 4.2, "in_stock": True},
    {"id": "H-620", "name": "LED desk lamp, dimmable", "price": 32.0, "rating": 4.5, "in_stock": True},
    {"id": "H-630", "name": "Weighted blanket 7 kg", "price": 75.0, "rating": 4.6, "in_stock": True},
    {"id": "H-640", "name": "Blackout curtains, pair", "price": 40.0, "rating": 4.3, "in_stock": True},
]

CASES = [
    # Needs stated without product names
    dict(id="rain-running-audio", query="headphones for running in the rain", limit=5,
         must=["A-110"], bad=["A-140", "A-120", "B-220"], first=["A-110"]),
    dict(id="sleep-bright-bedroom", query="something to help me sleep better in a bright bedroom", limit=5,
         must=["H-640"], bad=["K-330", "S-420", "E-550"]),
    dict(id="back-pain-work", query="my back hurts after long days working from home", limit=5,
         must=["H-600"], first=["H-600", "H-610"], bad=["K-310", "S-450"]),
    dict(id="camping-weekend", query="going camping next weekend, what do I need", limit=5,
         must=["S-450"], bad=["S-460", "K-330", "H-600"]),
    dict(id="coffee-at-home", query="I want to make great coffee at home", limit=3,
         must=["K-320"], ok=["K-320", "K-330", "K-350"], max_n=3),
    dict(id="long-flight", query="long flight coming up, I want to not hear the engines", limit=4,
         must=["A-130"], first=["A-130"], bad=["K-310", "H-610"]),
    dict(id="travel-light", query="a bag for a weekend city trip, flying with hand luggage only", limit=3,
         must=["B-210"], bad=["B-230", "K-300"], first=["B-210", "B-200"]),
    dict(id="gift-cook", query="gift for a friend who loves cooking", limit=5,
         must=["K-310"], ok=["K-300", "K-310", "K-320", "K-330", "K-340", "K-350"]),
    dict(id="phone-dying", query="my phone battery never lasts the day", limit=3,
         must=["E-510"], ok=["E-510", "E-520", "E-500"]),
    dict(id="video-calls", query="look and sound better on video calls", limit=4,
         must=["E-550"], bad=["K-300", "S-420"]),
    dict(id="home-gym", query="start working out at home with little space", limit=3,
         must=["S-420", "S-410"], bad=["S-450", "K-330"]),
    dict(id="pool-party", query="music at the pool party, it'll get splashed", limit=3,
         must=["E-540"], first=["E-540", "A-110"], bad=["A-120", "H-620"]),
    # Name-like searches
    dict(id="name-usbc", query="usb-c cable", limit=5,
         must=["E-500"], ok=["E-500", "E-520", "E-510"], first=["E-500"]),
    dict(id="name-skillet", query="skillet", limit=5,
         must=["K-300"], first=["K-300"], ok=["K-300", "K-340"]),
    # Stock: the out-of-stock best match must never appear
    dict(id="oos-sleeping-bag", query="warm sleeping bag for winter", limit=5, bad=["S-460"]),
    # Nothing suits: expect an empty strip
    dict(id="none-banana", query="fresh bananas", limit=5, empty=True),
    dict(id="none-car-tyres", query="winter tyres for my car", limit=5, empty=True),
    dict(id="none-baby", query="baby stroller", limit=5, empty=True),
    dict(id="none-medicine", query="something for a headache", limit=5, empty=True),
    # Restraint: few fit, don't fill up to limit
    dict(id="restraint-espresso", query="espresso machine", limit=5,
         must=["K-330"], max_n=2, first=["K-330"]),
    dict(id="restraint-yoga", query="yoga mat", limit=5,
         must=["S-410"], max_n=2, first=["S-410"]),
    dict(id="restraint-knife", query="knife for chopping vegetables", limit=5,
         must=["K-310"], max_n=2, first=["K-310"]),
    # Limit
    dict(id="limit-1", query="headphones", limit=1, max_n=1,
         first=["A-100", "A-130", "A-110", "A-120"], bad=["A-140"]),
    dict(id="limit-2-kitchen", query="things for my kitchen", limit=2, max_n=2,
         ok=["K-300", "K-310", "K-320", "K-330", "K-340", "K-350"]),
    # Different language
    dict(id="italian-rain", query="cuffie per correre sotto la pioggia", limit=3,
         must=["A-110"], bad=["A-140", "A-120"]),
    dict(id="italian-none", query="pomodori freschi", limit=5, empty=True),
    # Ordering by fit, not rating/price
    dict(id="order-weights", query="strength training weights", limit=5,
         must=["S-420"], first=["S-420"]),
    dict(id="order-hike-rain", query="rain protection for a hike", limit=3,
         must=["S-440"], first=["S-440", "B-230"], bad=["K-350"]),
    dict(id="order-reading", query="read books at night in bed without a lamp", limit=3,
         must=["E-530"], first=["E-530"], bad=["K-350"]),
    dict(id="order-desk-light", query="better lighting for my desk", limit=3,
         must=["H-620"], first=["H-620"], bad=["H-640"]),
]
