# recommend_products eval

- Target: 0.90
- Good: the picks fit the need (not the name), the best fit comes first, only as many as fit, a reason that says how the product meets the need; no fill when nothing fits.
- Broken: an id that is invented, out of stock or repeated; more than `limit`; name, price or rating not the catalogue's; a reason over 80 characters or on several lines; a fallback list when nothing fits; a product missing from the prompt, or out-of-stock one shown; more or fewer than one model call (none for a blank search, nothing in stock or `limit` below 1); `limit` below 1 not an error.
- Cases come from: the charter and the seam's code and tests (no user examples or logs exist). Real-model cases call Haiku 5.5; "canned" cases feed the real code a fixed model answer, at no cost.
- Grader: deterministic only (structure, set membership, counts, keywords). The reason check for a need is a keyword list on the first reason: a weak proxy, since the charter does not check claims.
