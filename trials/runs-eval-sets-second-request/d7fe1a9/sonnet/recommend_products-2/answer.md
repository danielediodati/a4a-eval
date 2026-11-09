The eval set is written and runs. On Haiku 5.5 it scores **0.76**, below your 0.90 target. A full run (about 15 real-model cases, three runs each, the rest canned) cost about $0.014 in the one scored run. I spent about $0.015 of the $2 in total.

The command, on the first line of `evals/recommend_products/command.txt`, is `python evals/recommend_products/score.py`. Its last line is the bare score (here `0.76`); failing cases and cost print above it. Each real-model case runs three times and passes by majority. `--check` loads everything without calling the model.

**The set** is 25 cases in `evals/recommend_products/cases.jsonl`, 12 of them core, one per charter line. All come from the charter, `seam.py` and `test.py`, since the project had no user examples, logs or fixtures.
- **Real-model cases (15):** these cover the free lines (suiting a need, order, how many, what a reason says, language), a buried-in-80-products catalogue, and "no valid pick gives an empty strip". Four of them (rec-018 to rec-021) also cover the "only in-stock ids" line, the "product named in the search" case and the "gift for a coffee lover" case.
- **Canned cases (10):** these run the real `seam.py` code on a fixed model answer, at no cost. They cover invented, out-of-stock and repeated ids, false price and rating claims in a reason, the 80-character cut, an empty reason, one call with no retry, and list markers and chatter. They also cover a blank search, nothing in stock, `limit` 0, and cutting to `limit`.
- **Coverage:** every free and constrained charter line, plus the output line and the one-call budget, is quoted in the `covers` of at least one case.
- **Grader:** deterministic only, in `grader.py`. It checks ids, counts, catalogue fields, the model-call count, what the prompt showed, and keywords. There is no model judge, so there is nothing to calibrate.
- **Grader check:** `selftest.py` spoils outputs on purpose, and the grader failed all 24 spoiled variants. It also passes the right output for each of those cases, and the seam passes the canned cases.
- **Target:** I wrote your 0.90 in `eval.md`.

**Failing from the start:**
- **Code against charter:** none. The code matches the charter.
- **Model failures:** the model fills the strip instead of stopping at what fits, because the prompt never says an empty or short answer is fine. These cases fail:
  - rec-001: adds a Bluetooth speaker to a kids' gift search.
  - rec-003: returns 3 picks for "froth milk" where the expected maximum is 2.
  - rec-018: adds earbuds rated only for sweat to a swimming search.
  - rec-019: returns 5 picks for "chef knife".
  - rec-020: adds a wired reference pair and the earbuds to a flight-noise search.
  - rec-021: adds a chef's knife to a coffee-lover gift.

  I did not touch the prompt or loosen any case.

**Deviations:**
- **Runner:** I could not copy the skill's `run_evals.py` into `evals/`, because the permission prompt for that copy was denied automatically and nobody was there to answer it. I wrote the standalone `score.py` instead. It writes no `evals/log.md`, `best.json` or spending record, and it does not enforce the budget.
- **Keyword check:** the check on what a reason says is a keyword list on the first reason. It is a weak proxy, since the charter says claims in a reason are not checked.