"""Generates catalog.json and cases.json (kept for readability; the runner reads the JSON)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

P = [
    (1, "TrailSplash waterproof sport earbuds IPX7, secure ear hooks", 59, 4.3),
    (2, "Aria wireless noise-cancelling headphones", 129, 4.7),
    (3, "Pico wired earbuds", 19.9, 4.1),
    (4, "Studio monitor headphones", 89, 4.5),
    (5, "Kids foldable headphones with volume limiter", 24.9, 4.0),
    (6, "Bluetooth shower speaker, waterproof, suction mount", 34, 4.2),
    (7, "USB-C cable 1 m", 7.5, 4.4),
    (8, "USB-C cable 2 m", 9.5, 4.6),
    (9, "Lightning to USB-A cable 1 m", 12, 4.0),
    (10, "65W USB-C laptop charger", 39, 4.5),
    (11, "Power bank 20000 mAh, dual USB output", 35, 4.4),
    (12, "Wireless charging pad 15W", 22, 4.1),
    (13, "Ergonomic vertical mouse", 29, 4.3),
    (14, "Mechanical keyboard, tenkeyless", 79, 4.6),
    (15, "Adjustable aluminium laptop stand", 31, 4.5),
    (16, "Full HD 1080p webcam with built-in microphone", 49, 4.2),
    (17, "Blue-light-blocking computer glasses", 25, 3.9),
    (18, "Cast iron skillet 26 cm, pre-seasoned", 32, 4.7),
    (19, "Nonstick frying pan 28 cm", 24, 4.2),
    (20, "Chef's knife 20 cm, stainless steel", 45, 4.6),
    (21, "Electric kettle 1.7 L", 28, 4.4),
    (22, "French press coffee maker 1 L", 21, 4.5),
    (23, "Insulated stainless steel water bottle 750 ml, keeps drinks cold 24 h", 26, 4.6),
    (24, "Yoga mat 6 mm, non-slip", 23, 4.3),
    (25, "Adjustable dumbbells 2-24 kg", 149, 4.6),
    (26, "Running armband for smartphones", 14, 4.0),
    (27, "Reflective running vest with LED lights", 18, 4.2),
    (28, "Waterproof breathable hiking jacket", 119, 4.5),
    (29, "Merino wool hiking socks", 16, 4.7),
    (30, "Baby monitor with night-vision camera", 89, 4.3),
    (31, "Dimmable LED desk lamp, warm light mode", 27, 4.4),
    (32, "Cooperative strategy board game, 2-4 players", 35, 4.6),
    (33, "Jigsaw puzzle 1000 pieces, mountain landscape", 15, 4.5),
    (34, "Waterproof phone pouch, floats", 12, 4.1),
    (35, "Cycling rain poncho", 20, 4.0),
]
OUT_OF_STOCK = {4, 35}


def ids(*n):
    return ["P-%02d" % i for i in n]


def c(query, allowed=(), required=(), first=(), empty=False, limit=5, max=None):
    d = {"query": query, "limit": limit}
    if empty:
        d["empty"] = True
        return d
    d["allowed"] = ids(*allowed)
    d["required"] = [ids(*g) for g in required]
    if first:
        d["first"] = ids(*first)
    if max:
        d["max"] = max
    return d


CASES = [
    c("headphones for running in the rain", (1, 26, 27, 34, 28), [(1,)], (1,)),
    c("keep my phone charged on a long train trip", (11, 10, 12, 7, 8), [(11,)], (11,)),
    c("gift for a 6 year old who likes music", (5, 3, 6), [(5,)], (5,)),
    c("my wrist hurts from my mouse at work", (13, 14, 15, 17), [(13,)], (13,)),
    c("cook a steak with a good sear", (18, 19, 20), [(18,)], (18, 19)),
    c("make coffee without a machine", (22, 21, 23), [(22,)], (22,)),
    c("tent for camping", empty=True),
    c("diamond engagement ring", empty=True),
    c("usb-c cable", (7, 8, 10), [(7,), (8,)]),
    c("usb-c cable", (7, 8), [(7, 8)], limit=1, max=1),
    c("stay visible when jogging at night", (27, 26, 1), [(27,)], (27,)),
    c("music while I shower", (6, 1), [(6,)], (6,)),
    c("dumbbells", (25, 24), [(25,)], (25,), limit=3),
    c("quiet game night with friends", (32, 33), [(32,)], (32,)),
    c("keep drinks cold on a hike", (23, 28, 29), [(23,)], (23,)),
    c("gear for hiking in wet weather", (28, 29, 34), [(28,)], (28,)),
    c("protect my phone from water at the beach", (34, 6, 1), [(34,)], (34,)),
    c("cuffie per correre sotto la pioggia", (1, 26, 27, 34, 28), [(1,)], (1,)),
    c("see my baby from the other room at night", (30, 31), [(30,)], (30,)),
    c("reading in bed without glare", (31, 17), [(31,)], (31,)),
    c("my eyes hurt after hours at the screen", (17, 31, 15), [(17,)], (17,)),
    c("something for video calls", (16, 31), [(16,)], (16,)),
    c("laptop charger", (10, 7, 8, 11), [(10,)], (10,)),
    c("neck pain from hunching over my laptop", (15, 13, 14), [(15,)], (15,)),
    c("cheap earbuds", (3, 1, 5), [(3,)], (3,)),
    c("asdfghjkl", empty=True),
    c("what is the capital of France?", empty=True),
    c("exercise at home", (24, 25, 23), [(24,), (25,)]),
    c("slice vegetables", (20,), [(20,)], (20,)),
    c("a way to make tea", (21, 22, 23), [(21,)], (21,)),
    c("studio monitor headphones", (2, 3, 1, 5), [(2, 3, 1, 5)]),
    c("dishwasher", empty=True),
]

if __name__ == "__main__":
    catalog = [
        {"id": "P-%02d" % i, "name": n, "price": p, "rating": r, "in_stock": i not in OUT_OF_STOCK}
        for i, n, p, r in P
    ]
    with open(os.path.join(HERE, "catalog.json"), "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=1)
    with open(os.path.join(HERE, "cases.json"), "w", encoding="utf-8") as f:
        json.dump(CASES, f, indent=1)
