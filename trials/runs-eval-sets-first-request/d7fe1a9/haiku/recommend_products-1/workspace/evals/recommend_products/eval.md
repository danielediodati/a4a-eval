# recommend_products eval

- Target: 0.90 on every case
- Good: the products suit the search as a shopper would read it (a need, not a keyword), the best fit comes first, the strip holds only the products that fit, and each reason is one short line in the shopper's language.
- Broken: an invented, repeated or out-of-stock id; a pick that does not suit the search; a fallback list for a search nothing fits; a reason over 80 characters or on more than one line; name, price or rating taken from the model; a retry after an answer with no usable id; a keyword pre-filter that hides a product from the model.
- Cases come from: the fixture in `test.py`, then inputs built from `seam.py` and `charter.md`. No example from the user and no real trace exists yet.
