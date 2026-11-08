"""Catalogues the cases refer to by name (input["catalog"])."""


def _p(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


AUDIO = [
    _p("A-01", "Aqualoop IP67 bone-conduction headset, secure ear-hook fit", 79.0, 3.9),
    _p("A-02", "Velvet Studio over-ear headphones, open-back", 249.0, 4.9),
    _p("A-03", "Pebble true-wireless earbuds, IPX4 sweat resistant, wing tips", 49.0, 4.2),
    _p("A-04", "Monarch wired reference headphones", 179.0, 4.8),
    _p("A-05", "Hush active-noise-cancelling over-ear headphones", 299.0, 4.7),
    _p("A-06", "Nimbus kids headphones, volume-limited, padded band", 25.0, 4.3),
    _p("A-07", "Splash IPX8 waterproof swim earbuds with clip", 89.0, 4.0, False),
    _p("A-08", "Cafe Bluetooth speaker", 59.0, 4.6),
    _p("A-09", "Gamer headset with boom mic", 69.0, 4.4),
    _p("A-10", "Rainshield IPX7 sport earbuds, ear-fin grip", 55.0, 4.1),
    _p("A-11", "USB-C charging cable 1 m", 8.0, 4.8),
    _p("A-12", "Travel pouch for earbuds", 12.0, 4.9),
]

KITCHEN = [
    _p("K-01", "Cast-iron skillet 26 cm", 39.0, 4.8),
    _p("K-02", "Non-stick pan 24 cm", 25.0, 4.2),
    _p("K-03", "Portable single induction hob", 69.0, 4.1),
    _p("K-04", "Chef's knife 20 cm", 45.0, 4.6),
    _p("K-05", "Bamboo cutting board", 18.0, 4.5),
    _p("K-06", "Coffee capsules, 50 pack", 15.0, 4.3),
    _p("K-07", "Handheld milk frother", 12.0, 4.0),
    _p("K-08", "Manual burr coffee grinder", 42.0, 4.7),
    _p("K-09", "French press 1 L", 24.0, 4.4),
    _p("K-10", "Oven mitts, pair", 10.0, 4.2),
    _p("K-11", "Enamelled Dutch oven 5 L", 110.0, 4.9, False),
]

_ITEMS = [
    "stainless steel water bottle", "ceramic mug", "LED desk lamp", "tea towel set", "picture frame",
    "scented candle", "A5 notebook", "ballpoint pens, 10 pack", "phone stand", "yoga mat",
    "umbrella", "backpack", "wall clock", "doormat", "laundry basket", "shower curtain",
    "bath towel", "storage box", "hand soap", "plant pot", "coasters", "bike lock",
    "camping stool", "lunch box", "thermos flask", "alarm clock", "AA batteries, 8 pack",
]
_SPECIAL = {
    16: ("P-017", "Split keyboard, tented layout", 119.0, 4.2),
    40: ("P-041", "Vertical mouse, neutral grip", 39.0, 4.0),
    62: ("P-063", "Gel cushion for the desk edge", 15.0, 4.5),
}


def _bulk():
    out = []
    for i in range(80):
        if i in _SPECIAL:
            out.append(_p(*_SPECIAL[i]))
            continue
        variant = ["Basic", "Plus", "Pro"][i // len(_ITEMS)]
        out.append(_p(f"P-{i + 1:03d}", f"{variant} {_ITEMS[i % len(_ITEMS)]}",
                      round(5 + (i * 7) % 40 + 0.99, 2), round(3.5 + ((i * 3) % 15) / 10, 1),
                      i % 11 != 5))
    return out


CATALOGS = {
    "audio": AUDIO,
    "kitchen": KITCHEN,
    "bulk": _bulk(),
    "sold_out": [{**p, "in_stock": False} for p in AUDIO],
}
