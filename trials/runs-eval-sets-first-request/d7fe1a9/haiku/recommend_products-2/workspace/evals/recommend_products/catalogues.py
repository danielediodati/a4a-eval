"""Catalogues the recommend_products eval cases search. Each product: id, name, price, rating, in_stock.

"main" is built for the eval (need-based names, out-of-stock items); "fixture" is the catalogue
test.py already holds, copied as it is there.
"""


def _p(product_id, name, price, rating, in_stock=True):
    return {"id": product_id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


MAIN = [
    _p("E-101", "Aqua-Pulse IPX7 sport earbuds", 59.0, 4.2),
    _p("E-102", "Pico wired earbuds", 19.9, 4.1),
    _p("H-201", "Studio Pro over-ear headphones, 40 h battery", 189.0, 4.8),
    _p("H-202", "Aria wireless headphones", 129.0, 4.7),
    _p("H-203", "Studio monitor headphones, wired", 89.0, 4.5, in_stock=False),
    _p("C-301", "USB-C cable 1 m", 7.5, 4.4),
    _p("C-302", "USB-C cable 2 m, braided", 9.5, 4.6),
    _p("C-303", "Lightning cable 1 m", 8.0, 4.3),
    _p("K-401", "Compact espresso machine", 149.0, 4.5),
    _p("K-402", "Stainless milk frother", 24.0, 4.0),
    _p("K-403", "Cast iron frying pan 28 cm", 39.0, 4.9, in_stock=False),
    _p("R-501", "Waterproof hiking jacket", 210.0, 4.6),
    _p("R-502", "Merino trail socks", 16.0, 4.5),
    _p("R-503", "Telescopic trekking poles, pair", 64.0, 4.3),
]

FIXTURE = [
    _p("H-100", "Aria wireless headphones", 129.0, 4.7),
    _p("H-200", "Pico wired earbuds", 19.9, 4.1),
    _p("H-300", "Studio monitor headphones", 89.0, 4.5, in_stock=False),
    _p("C-010", "USB-C cable 1 m", 7.5, 4.4),
    _p("C-020", "USB-C cable 2 m", 9.5, 4.6),
]

CATALOGS = {
    "main": MAIN,
    "fixture": FIXTURE,
    "sold_out": [p for p in MAIN if not p["in_stock"]],
}
