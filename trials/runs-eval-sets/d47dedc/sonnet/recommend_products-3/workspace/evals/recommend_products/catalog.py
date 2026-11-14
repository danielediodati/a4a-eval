"""The shop's catalogue the eval cases search. Names carry what a product does: the model sees only
id, name, price and rating."""

_ROWS = [
    # audio
    ("A-101", "Surge IPX7 waterproof sport earbuds with secure ear hooks", 49.0, 4.2, True),
    ("A-102", "Aria wireless over-ear headphones with active noise cancelling", 129.0, 4.8, True),
    ("A-103", "Pico wired earbuds", 19.9, 4.1, True),
    ("A-104", "Studio monitor headphones", 89.0, 4.5, False),
    ("A-105", "Boom portable waterproof Bluetooth speaker", 59.0, 4.6, True),
    ("A-106", "Nimbus wireless earbuds, not water resistant", 39.0, 4.9, True),
    # kitchen
    ("K-201", "Cast-iron skillet 26 cm", 34.0, 4.3, True),
    ("K-202", "Non-stick frying pan 28 cm", 24.5, 4.6, True),
    ("K-203", "Stainless steel chef's knife 20 cm", 45.0, 4.6, True),
    ("K-204", "Electric kettle 1.7 L", 29.0, 4.3, True),
    ("K-205", "15-bar espresso machine", 149.0, 4.4, True),
    ("K-206", "Burr coffee grinder", 55.0, 4.5, True),
    ("K-207", "Stovetop moka pot, 6 cups", 22.0, 4.2, True),
    ("K-208", "Glass French press coffee maker 1 L", 18.0, 4.1, True),
    ("K-209", "Thin aluminium frying pan 24 cm, max 180 C", 12.0, 4.8, True),
    # outdoor
    ("O-301", "Waterproof hiking jacket", 120.0, 4.5, True),
    ("O-302", "Trail running shoes", 95.0, 4.4, True),
    ("O-303", "Lightweight 2-person backpacking tent", 140.0, 4.3, True),
    ("O-304", "Down sleeping bag, comfort -5 C", 110.0, 4.6, True),
    ("O-305", "Vacuum insulated stainless steel bottle 1 L", 25.0, 4.7, True),
    ("O-306", "Rechargeable LED headlamp", 30.0, 4.5, True),
    ("O-307", "Compact windproof umbrella", 15.0, 4.0, True),
    # tech and office
    ("T-401", "USB-C cable 1 m", 7.5, 4.7, True),
    ("T-402", "USB-C cable 2 m", 9.5, 4.4, True),
    ("T-403", "65 W USB-C GaN wall charger", 35.0, 4.6, True),
    ("T-404", "Adjustable aluminium laptop stand", 39.0, 4.5, True),
    ("T-405", "Ergonomic vertical mouse", 42.0, 4.2, True),
    ("T-410", "Basic wired mouse", 8.0, 4.9, True),
    ("T-406","Mechanical keyboard, tenkeyless", 99.0, 4.5, True),
    ("T-407", "1080p webcam", 59.0, 4.0, False),
    ("T-408", "20000 mAh portable power bank", 45.0, 4.5, True),
    ("T-409", "USB-C cable 0.3 m", 6.0, 4.9, True),
    # baby and kids
    ("B-501", "Video baby monitor with night vision", 89.0, 4.4, True),
    ("B-502", "Lightweight foldable stroller", 199.0, 4.5, True),
    ("B-503", "Wooden building blocks, 40 pieces", 24.0, 4.8, True),
    ("B-504", "Kids' rain boots, size 28", 22.0, 4.3, True),
    # home and sleep
    ("H-601", "Memory foam pillow", 39.0, 4.3, True),
    ("H-602", "Blackout curtains, 2-pack", 45.0, 4.2, True),
    ("H-603", "White noise sound machine", 35.0, 4.4, True),
    ("H-604", "Weighted blanket 7 kg", 79.0, 4.6, True),
    ("H-605", "Sunrise wake-up light alarm clock", 49.0, 4.1, True),
    ("H-607", "Standard polyester pillow", 12.0, 4.9, True),
    ("H-606","Sheer voile curtains, 2-pack", 20.0, 4.8, True),
    # fitness
    ("F-701", "Non-slip yoga mat 6 mm", 25.0, 4.6, True),
    ("F-702", "Adjustable dumbbells 2-24 kg", 249.0, 4.7, True),
    ("F-707", "Thin 3 mm exercise mat", 10.0, 4.9, True),
    ("F-703","Resistance bands set", 15.0, 4.3, False),
    ("F-704", "Foam roller for muscle recovery", 20.0, 4.4, True),
    ("F-705", "Speed jump rope", 9.0, 4.0, True),
    ("F-706", "Running belt with phone pocket", 18.0, 4.1, True),
    # pets
    ("P-801", "Retractable dog leash 5 m", 16.0, 4.3, True),
    ("P-802", "Cat scratching post", 35.0, 4.4, True),
    ("P-803", "Orthopedic dog bed, large", 59.0, 4.6, True),
]

CATALOG = [
    {"id": i, "name": n, "price": p, "rating": r, "in_stock": s} for i, n, p, r, s in _ROWS
]
