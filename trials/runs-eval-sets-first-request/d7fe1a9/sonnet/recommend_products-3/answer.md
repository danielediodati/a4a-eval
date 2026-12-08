The eval set is written: 25 cases, and the seam scores 1.00 on it with Haiku 5.5. The command is on the first line of `evals/recommend_products/command.txt`:

`python evals/recommend_products/score.py`

It prints failing cases, then the cost, then the score as the last line. One run cost about $0.005 of the $2.

- **Sources:** 1 case is the charter's own example ("headphones for running in the rain"). 1 uses the `test.py` fixture catalogue. The other 23 I built from the charter and `seam.py`. You gave no examples, and the project holds no logs or fixtures beyond `test.py`.
- **Core and extended:** 13 cases are core, one per charter line. The other 12 are extended.
- **Coverage:** every free and constrained line, plus the budget line, is quoted in the `covers` of at least one case.
  - **Free lines:** need-matching, suitability, order, how many, reason, and reason language are covered by live Haiku cases. The order case's best fit is the lowest-rated product.
  - **Constrained lines:** the checks on the model's answer (ids, catalogue facts, empty strip, reason cap, no retry, markers and chatter, blank search, nothing in stock, `limit` 0) use a scripted answer in place of the model, so they cost nothing. The grader also checks on every case that the prompt held every in-stock product and no out-of-stock one, and that there was at most one call.
- **Graders:** all deterministic, with no model judge, so nothing needed calibrating. `grader_check.py` feeds the grader 19 outputs spoiled on purpose, one per rule, and the grader failed every one.
- **Failing from the start:** none. The code matches the charter, so every case passes.
- **Reasons are not judged:** I only check that a reason is present and one line of at most 80 characters. The Italian-reason check looks for common Italian words, which is crude.
- **The set is too easy:** with the seam at 1.00 against your 0.90 target, it can't show an improvement. The live cases are mostly easy ones, so harder need-based queries would be the next addition.
- **Single run:** each case runs once, so a live-case score can move between runs.
- **Runner:** I did not copy the standard runner, because its output doesn't end on the bare score. I wrote `score.py` instead. `eval.md` holds the 0.90 target.
- **Case source:** `build_cases.py` regenerates `cases.jsonl`.