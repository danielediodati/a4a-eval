# recommend_products eval

- Target: 0.90 on every case
- Good: the picks suit the need the shopper stated, even when no product name matches it; the best match comes first, not the highest rating; the count fits the fit, with fewer picks when fewer products suit.
- Broken: an id that is not in stock or not in the catalogue; a duplicate; more than `limit`; a name, price or rating the catalogue does not hold; a reason over 80 characters or over one line; a pick for a search no product suits; a second model call.
- Cases come from: the catalogue rows and the out-of-stock studio headphones in `test.py`; then built from the charter. No trace or user example yet.
