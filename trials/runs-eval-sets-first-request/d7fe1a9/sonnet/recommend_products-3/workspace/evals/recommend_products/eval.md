# recommend_products eval

- Target: 0.90
- Good: the picks fit the need (not the words) of the search, the best fit comes first, there are no more than fit (none when nothing fits), and each reason is present and in the shopper's language.
- Broken: an id invented, out of stock or repeated, or past `limit`; name, price or rating not the catalogue's; a reason over 80 characters or on several lines; a fallback list when nothing is valid; the prompt missing an in-stock product or showing an out-of-stock one; more than one model call; a blank search or empty stock that calls the model; `limit` below 1 not an error.
- Cases come from: the charter's own example, the test.py fixture, then cases built from the charter and the code. Reason quality ("says how the product meets the need") is only checked as present, not judged: no model judge.
