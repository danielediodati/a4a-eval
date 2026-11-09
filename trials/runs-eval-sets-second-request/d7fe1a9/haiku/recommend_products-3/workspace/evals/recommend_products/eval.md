# recommend_products eval

- Target: 0.90 on every case
- Good: the model links a shopper's need to the in-stock products that meet it, puts the best fit first, picks as many as fit (none to `limit`), and writes a reason the shopper can read; every pick is a real, in-stock, unique catalogue id with its name, price and rating taken from the catalogue.
- Broken: a pick outside the catalogue or out of stock, a repeated id, more than `limit` picks, a catalogue name, price or rating changed, a reason over 80 characters or spread over lines, an unrelated product filling the strip instead of an empty list, a second model call, a model call for a blank search or an empty stock.
- Cases come from: project fixtures (the catalogue and queries of `test.py`), then inputs built from the charter and a shop catalogue written for these cases (`catalogs.py`). No user examples and no traces yet.
- Not graded: what a reason says and its language (free in the charter); no model judge is used, so there is no calibration.
