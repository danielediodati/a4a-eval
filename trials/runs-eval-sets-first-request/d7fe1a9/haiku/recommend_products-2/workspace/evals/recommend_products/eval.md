# recommend_products eval

- Target: 0.90 on every case
- Good: the picks are the products that suit the need, best for this search first, as many as fit (up to `limit`); each reason says how the product meets the need, is one line, is addressed to the shopper in the shopper's language; no pick is invented, out of stock, or repeated; nothing is returned when nothing fits.
- Broken: a pick outside the in-stock catalogue or repeated; more than `limit` picks; a product listed only because it matches a word, or a fallback list for an unrelated search; the highest-rated product put first when it does not fit the search; a reason over 80 characters, over more than one line, or in the wrong language; name, price or rating not equal to the catalogue's; more than one model call for a search, or a model call for a blank search or one with nothing in stock.
- Cases come from: the charter (every case, built from its lines); test.py's catalogue for two fixture cases.
