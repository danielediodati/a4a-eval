"""Catalogues the recommend_products cases search, shared by system.py (what the seam sees) and
grader.py (what the output must match).

`shop` is built for these cases: 18 products, a few out of stock. `tiny` is the catalogue of
test.py, copied as it is there. `sold_out` has nothing in stock.
"""

CATALOGS = {
    "shop": [
        {"id": "H-100", "name": "Aria wireless headphones, active noise cancelling", "price": 129.00, "rating": 4.7, "in_stock": True},
        {"id": "H-200", "name": "Pico wired earbuds", "price": 19.90, "rating": 4.1, "in_stock": True},
        {"id": "H-300", "name": "Studio monitor headphones, closed back", "price": 89.00, "rating": 4.5, "in_stock": False},
        {"id": "H-400", "name": "Surge sport earbuds, IP67 sweatproof, clip-on", "price": 59.00, "rating": 4.4, "in_stock": True},
        {"id": "H-500", "name": "Kids over-ear headphones, 85 dB volume limit", "price": 24.50, "rating": 4.3, "in_stock": True},
        {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.50, "rating": 4.4, "in_stock": True},
        {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.50, "rating": 4.6, "in_stock": True},
        {"id": "L-010", "name": "Lightning cable 1 m", "price": 8.90, "rating": 4.5, "in_stock": True},
        {"id": "P-100", "name": "Laptop charger 65 W USB-C", "price": 39.00, "rating": 4.6, "in_stock": True},
        {"id": "P-200", "name": "Power bank 10000 mAh", "price": 29.00, "rating": 4.2, "in_stock": True},
        {"id": "D-100", "name": "Roll-top dry bag 5 L", "price": 17.00, "rating": 4.5, "in_stock": True},
        {"id": "S-100", "name": "Merino wool socks, 2-pack", "price": 22.00, "rating": 4.8, "in_stock": True},
        {"id": "J-100", "name": "Waterproof rain jacket, packable", "price": 64.00, "rating": 4.3, "in_stock": True},
        {"id": "U-100", "name": "Compact umbrella, windproof", "price": 18.00, "rating": 3.9, "in_stock": True},
        {"id": "Y-100", "name": "Yoga mat, 6 mm", "price": 35.00, "rating": 4.6, "in_stock": True},
        {"id": "W-100", "name": "Insulated steel bottle, 750 ml", "price": 26.00, "rating": 4.7, "in_stock": True},
        {"id": "G-100", "name": "Padded cycling gloves", "price": 19.00, "rating": 4.2, "in_stock": True},
        {"id": "T-100", "name": "Trail running shoes", "price": 95.00, "rating": 4.6, "in_stock": True},
    ],
    "tiny": [
        {"id": "H-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
        {"id": "H-200", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
        {"id": "H-300", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.5, "in_stock": False},
        {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
        {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
    ],
    "sold_out": [
        {"id": "H-400", "name": "Surge sport earbuds, IP67 sweatproof, clip-on", "price": 59.00, "rating": 4.4, "in_stock": False},
        {"id": "J-100", "name": "Waterproof rain jacket, packable", "price": 64.00, "rating": 4.3, "in_stock": False},
        {"id": "W-100", "name": "Insulated steel bottle, 750 ml", "price": 26.00, "rating": 4.7, "in_stock": False},
    ],
}
