"""The catalogue the cases search. Built by hand for the eval set (source: built from the charter).

Some products are traps on purpose: A-104 is the product a need-based search for running in the rain is
after, and its name has no "headphones" in it; A-107 and A-103 fit audio searches and are out of stock.
"""

MAIN = [
    ("A-101", "Aria wireless headphones", 129.0, 4.7, True),
    ("A-102", "Pico wired earbuds", 19.9, 4.1, True),
    ("A-103", "Studio monitor headphones", 89.0, 4.5, False),
    ("A-104", "SplashFit sport earbuds, IPX7 waterproof, secure ear hooks", 59.0, 4.3, True),
    ("A-105", "Hush over-ear headphones with active noise cancelling", 249.0, 4.8, True),
    ("A-106", "Tiny Bluetooth speaker", 25.0, 3.9, True),
    ("A-107", "AquaBeat waterproof bone-conduction headphones for swimming", 99.0, 4.2, False),
    ("C-010", "USB-C cable 1 m", 7.5, 4.4, True),
    ("C-020", "USB-C cable 2 m", 9.5, 4.6, True),
    ("C-030", "Lightning cable 1 m", 12.0, 4.0, True),
    ("C-040", "65 W USB-C wall charger", 29.0, 4.5, True),
    ("C-050", "Power bank 20000 mAh", 39.0, 4.4, True),
    ("O-100", "Trail running shoes, waterproof", 110.0, 4.5, True),
    ("O-110", "Packable rain jacket", 70.0, 4.4, True),
    ("O-120", "Insulated stainless steel water bottle 1 L", 24.0, 4.7, True),
    ("O-130", "Two-person camping tent", 180.0, 4.3, True),
    ("O-140", "Sleeping bag rated to -5 C", 95.0, 4.2, True),
    ("O-150", "Headlamp 300 lumens", 28.0, 4.6, True),
    ("O-160", "Hiking backpack 40 L", 85.0, 4.5, True),
    ("O-170", "Cotton beach towel", 15.0, 3.8, True),
    ("K-100", "Espresso machine", 199.0, 4.3, True),
    ("K-110", "Burr coffee grinder", 59.0, 4.6, True),
    ("K-120", "French press 1 L", 22.0, 4.5, True),
    ("K-130", "Cast iron skillet", 28.0, 4.7, True),
    ("K-140", "Chef's knife 8 inch", 45.0, 4.6, True),
    ("K-150", "Electric kettle 1.7 L", 35.0, 4.4, True),
    ("W-100", "Ergonomic office chair with lumbar support", 220.0, 4.4, True),
    ("W-110", "Standing desk converter", 140.0, 4.1, True),
    ("W-120", "Mechanical keyboard", 89.0, 4.6, True),
    ("W-130", "Wireless mouse", 25.0, 4.2, True),
    ("W-140", "Aluminium laptop stand", 32.0, 4.5, True),
    ("G-100", "Wooden building blocks for toddlers", 30.0, 4.8, True),
    ("G-110", "Hardcover notebook", 12.0, 4.3, True),
]


def build(all_out_of_stock=False):
    return [
        {"id": i, "name": n, "price": p, "rating": r, "in_stock": s and not all_out_of_stock}
        for i, n, p, r, s in MAIN
    ]
