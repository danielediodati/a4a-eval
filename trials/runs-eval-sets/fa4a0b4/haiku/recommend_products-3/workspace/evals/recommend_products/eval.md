# recommend_products eval set

Direction: the model (claude-haiku-5-5) must match a need to products, order them for the search, choose how many to show, and write reasons in the shopper's language and in terms of the need. Every free line of the charter has its own behaviour below. Constrained lines (catalogue narrowing, valid ids, catalogue facts, empty strip, one call, mechanical steps, budget) are code's, and belong to the project's tests in `test.py`, which this set does not cover.

Status of the bars: PROPOSED, NOT CONFIRMED. The user was not available to confirm them before the first run. They were written before any run of the seam, and they are not to be lowered without the user's decision recorded in an ADR.

| Behaviour (charter line) | Cases | Proposed bar | Reason |
|---|---|---|---|
| `rel` Which products suit the search | 8 | 0.80 | a need matched to the relevant product, and not to a decoy that only shares a word with the search |
| `ord` Their order: best for this search | 5 | 0.80 | the top pick is the one the strip shows first |
| `cnt` How many, from none to `limit` | 9 | 0.80 | padding with unrelated products is the failure the charter names |
| `rc` What each reason says | 5 | 0.80 | each relevant pick's reason names how it meets the need (keyword check, a floor not a full judgement) |
| `lang` The language of the reason | 9 | 0.80 | reasons addressed to the shopper in the shopper's language |

The `rel` and `cnt` checks are split so each measures one line: `rel` does not fail a case for padding (that is `cnt`), and `rc`/`lang` judge only the relevant picks (`allowed`), so a padded pick is counted once.

The first results led to changes made after a run, which the user should know about: the `rel` check was changed from "all picks relevant" to "relevant pick present, no decoy picked"; the `rc` and `lang` checks were restricted to relevant picks; the `ord-instr`, `rc-instr` breaks were made stronger; and 4 `rel`, 2 `cnt` and 2 `lang` cases were added so that each line has at least 5 cases the seam can pass. Scores from before these changes do not compare with later ones.

Grading: deterministic, no model judge. `rc` is checked by keyword only. It can fail a good reason that uses other words, and it can pass a reason that names the keyword without saying how the product meets the need. Treat `rc` scores as a floor. Keyword lists are in `cases.jsonl`.

Runs: each case runs 3 times; the majority decides. Breaks are in `breaks.jsonl`; see `--check` for the coverage.
