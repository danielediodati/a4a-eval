# recommend_products eval

- Target: 0.90 on every case
- Good: the picks suit the need, best first, as many as fit; each is a real in-stock product with its catalogue name, price and rating; each reason is one line of at most 80 characters; one model call per search, none for a blank search or an empty catalogue.
- Broken: an invented, out-of-stock, repeated or over-limit id; a name, price or rating the model wrote; a keyword pre-filter on the catalogue; a fallback list when nothing fits; a second model call; a limit below 1 that does not raise.
- Cases come from: the charter's lines, with products from the catalogue in test.py. The project holds no traces or user examples yet.
