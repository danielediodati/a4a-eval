# recommend_products eval

- Target: 0.90
- Good: picks that suit the need (not just the words), best fit first, as few as fit, up to `limit`, or none when nothing fits; each with a non-empty reason.
- Broken: an invented, out-of-stock or repeated id; more than `limit`; name/price/rating not the catalogue's; a reason over 80 characters or on several lines; a fallback list when no pick is valid; a second model call; a pre-filtered catalogue in the prompt; the model called on a blank search or empty stock; `limit` < 1 not an error.
- Cases come from: built from the charter and the seam's code (no examples, fixtures or logs from the project). Canned cases (`fake_answer`) replace the model's answer to test the code around it, at no cost.
- Grader: deterministic only (structural + reference sets); the quality of a reason's wording is not measured, claims in it are unchecked by charter.
- Command: see command.txt (`k=3` runs per model case, majority; canned cases once).
