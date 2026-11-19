# recommend_products eval set

Seam: `recommend_products` in `seam.py`, model Claude Haiku 5.5 (`claude -p --model claude-haiku-5-5`, no tools).
Run: `python evals/recommend_products/run.py` (from the project root). Each case runs 3 times; it passes on a majority.

## Behaviours (the charter's free lines)

| behaviour | charter line | cases | bar |
|---|---|---|---|
| relevance | Which products suit the search | rain-run*, tea-morning, ski-warm, phone-case-none, laptop-usbc, reading-bed, hike-rain | not confirmed |
| order | Their order: best for this search | swim-top, mud-shoes-top*, marathon-top, hike-jacket-top | not confirmed |
| count | How many, from none to `limit` | swim-thin*, usbc-desk-fill, waterproof-jacket-one, shoes-limit-one | not confirmed |
| reason_meets_need | What each reason says | rain-reason*, ski-reason, swim-reason, muddy-reason | not confirmed |
| addressed | The language of the reason: addressed to the shopper | addressed-en*, addressed-it, addressed-fr | not confirmed |

`*` marks the core case of a behaviour.

## Bars: not confirmed

The bars are not set. The user was away and could not confirm them before the first run, and the first run has been seen. Any bar written now would be fitted to that result, so none is given here. The user is to confirm a bar for each behaviour before the set is read as a gate.

## Graders

- relevance, order, count: deterministic checks on the picks (ids in the catalogue).
- reason_meets_need, addressed: judge `claude-sonnet-5-5`, a different model and prompt from the seam. **Not calibrated**: no calibration cases were built, so the judge's agreement with a human reading is unknown.

## First run (seam as it stands, Haiku 5.5, 3 runs per case)

Per behaviour, cases passing / total: relevance 5/7, order 4/4, count 2/4, reason_meets_need 3/4, addressed 0/3.

Failing cases, with what the seam did:
- phone-case-none: offers USB-C cables for an iPhone 15 case; nothing in the catalogue fits.
- hike-rain: fills with a shoe, a jacket and earbuds for a backpack search.
- usbc-desk-fill: adds headphones, a lamp, a teapot or a backpack to the two USB-C cables in about half the runs.
- waterproof-jacket-one: adds an insulated parka to the one waterproof jacket.
- muddy-reason: picks sweat-resistant earbuds for muddy hills; the reason does not meet the need.
- addressed-en, addressed-it, addressed-fr: reasons describe the product in the third person ("This insulated winter parka is…").

These are the seam's failures, not case errors; the cases were not changed after the run.

## Not done

- No breaks: the instruction and context breaks per free line were not written or run, so the set's sensitivity to a worse prompt is untested.
- No `--check` of the set's shape and no per-line case count check beyond the table above.
- The scripts and formats of the eval skill could not be read from this session, so the runner is a local one (`run.py`), not the skill's runner.
- Judge not calibrated (see above).
- Spend: `spend.json` records $0.137 across the first run and the debug calls; the cap is `EVAL_BUDGET_USD`, default 2.00.
