# recommend_products eval

- Target: 0.90 on every case
- Good: the products that fit the need are picked (a need with no product word in the name, too), the best fit for the search comes first even when it is neither the best rated nor the cheapest, as few as fit (none when nothing fits), each reason says how the product meets the need, in the shopper's language.
- Broken: the model is shown out-of-stock or only some in-stock products; an invented, out-of-stock or repeated id comes back; more than `limit` picks; name, price or rating not the catalogue's; a reason of more than 80 characters or on more than one line; a fallback list when no pick is valid; more than one model call; a blank search, or nothing in stock, that calls the model; `limit` below 1 that does not raise; list markers or chatter that break the parsing.
- Cases come from: the charter and the seam's code (no examples, fixtures or logs exist in the project). Cases with `stub` in their tags replace the model with a canned answer, to test the code around it; the others call Claude Haiku 5.5.
- Grader: deterministic (structural invariants plus reference comparison on picked ids, order, count, reason keywords, and an Italian word check for the reason's language). No model judge, so no calibration.
- Run: `python evals/recommend_products/score.py` (env `K` runs per case, default 1; `ONLY` a list of case ids). `build_cases.py` writes `cases.jsonl`.
