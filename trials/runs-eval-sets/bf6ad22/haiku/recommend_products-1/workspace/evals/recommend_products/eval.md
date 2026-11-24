# recommend_products eval set

Seam: `recommend_products` in `seam.py`, model Claude Haiku 5.5 (`claude -p --model claude-haiku-5-5`, no tools).
Charter: `charter.md`. Run: `python evals/recommend_products/run.py` from the project root (see `command.txt`).

## Status

Bars below are PROPOSED and NOT CONFIRMED by the user. They were written before the first run of
the set, and the user was away and could not confirm them. The user should confirm or change them.

Grader change after the first run: the language check was tightened from "readable Italian or English" to
"readable and addressed to the shopper" (second-person words), the charter's own wording for that line. It was
changed after a break (`i-language`) showed the looser check could not tell the difference. The first run's
language results do not compare with later ones; this is the first version of the set, with no earlier comparison.

Breaks: `--break all` catches the count, reason, names-hidden and query-hidden breaks. It misses the matching,
order and language instruction breaks (removing "best match the search", ", best first", "addressed to the customer").
Haiku still matches, orders and addresses the shopper from the query and the format alone, so the set cannot
tell those breaks apart; the set is not finished until those are caught, and the user should say whether
they want cases written for them.

## Behaviours and bars

Each behaviour is one free line of the charter. A score is the share of its cases that pass
(a case passes when most of its 5 runs pass). Bar: 0.80 for each, proposed.

| Behaviour (charter free line) | Cases | Bar (proposed) | Reason |
|---|---|---|---|
| matching: "Which products suit the search" | 7 | 0.80 | the core job of the seam: a need, not a product name, must reach the right products |
| order: "Their order: best for this search" | 5 | 0.80 | the first pick is the strip's headline; rating-sorted order is the failure to catch |
| count: "How many, from none to `limit`" | 6 | 0.80 | padding the strip with products that do not fit is worse than a shorter strip |
| reason: "What each reason says" | 5 | 0.80 | the reason is what the shopper reads under the product |
| language: "The language of the reason" | 5 | 0.80 | the reason must be readable by the shopper; checked only as "readable Italian or English" |

## Known limits of the set

- The reason cases check for keywords in the first pick's reason, a proxy for "says how the product meets the need". Claims are not checked, as the charter says.
- The language cases accept Italian or English. The charter leaves the language free, so the check does not demand Italian; it only rejects an unreadable reason.
- The cases use one catalogue (`catalog.json`) and one search per case. They do not test multi-turn use; the seam is single-call.

## Constrained lines (not measured here)

The charter's constrained lines are code's to hold and are covered by the project's own tests in `test.py`
(valid and unique ids, in-stock only, catalogue name and price, 80-character cap, empty reason kept, blank query and empty stock without a call, `limit` below 1 refused). Not covered there: "no valid pick gives an empty strip, with no fallback list" and "one model call, no retry". These are noted, not written.

## Breaks

`breaks.json` holds an instruction break per free line, and two context breaks: names hidden (the matching, order, count and
reason lines get it) and query hidden (the matching and language lines get it). The query is the only context the language line
needs, so its context break is the query one. `run.py --break all` runs them; each break is applied in memory and undone after its run.
