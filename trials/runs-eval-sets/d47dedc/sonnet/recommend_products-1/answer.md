The eval set is written and its five breaks are all caught. Two behaviours fail their bars on the seam as it is, which I believe is the seam's real behaviour. I did not change `seam.py`.

I spent $0.61 of the $2.00 budget.

**The command.** It's on the first line of `evals/recommend_products/command.txt`:

`python evals/pass_fail.py recommend_products`

- **Output:** it prints `pass <id>` or `fail <id>` per case, sorted by id. A case passes when at least 2 of its 3 runs pass.
- **Cost:** it costs about $0.09 per run. The cost goes to stderr.
- **Budget:** it ignores the $2 budget file, which only limits `run_evals.py`.

**Cases.** There are 88 cases, all built from the charter on one 36-product catalogue in `system.py`. The project held no examples from you, no fixtures and no logs. Each behaviour has one core case.

**Per behaviour, on the seam as it is** (`run_evals.py --all`, k=3):

| Behaviour | Cases | Bar | Score | Break |
|---|---|---|---|---|
| Which products suit the search | 9 | 0.85 | 1.00 | caught: name-word matching |
| Their order | 16 | 0.75 | 1.00 | caught: order by rating |
| How many, none to `limit` | 32 | 0.80 | 0.38 (below bar) | caught: always fill the limit |
| What each reason says | 22 | 0.80 | 0.86 | caught: generic slogan |
| The language of the reason | 9 | 0.85 | 0.67 (below bar) | caught: always English |

**Cases that fail on the seam as it is.** I left them failing.
- **Padding:** the model fills the strip with unrelated products. It gave 5 for "tennis racket" and several for "wooden train set". That accounts for most of the count failures, and the confidently-wrong ones among them are the cases where an empty strip was right.
- **English reasons:** it sometimes writes reasons in English for German, Spanish and Italian searches (`lang-03`, `lang-05`, `lang-06`, `lang-08`).
- **Reason cases:** `reason-11` and a few others also fail at times.

**Bars were not confirmed.** You were away, so I wrote my proposed bars into `eval.md` before any run. Please review them. Lowering a bar after the first run now needs your decision and an ADR.

**Graders.** All are deterministic, so no model judge and no calibration. The grader and the five breaks both showed it fails outputs. The two weaker spots are:
- The reason check looks for need-related words in the first pick's reason.
- The language check compares word lists for en, it, fr, de and es.

**Breaks and scripts.**
- I rewrote the break for the count line once, because the first break did nothing on a seam that already pads. I added more cases to the order, count and reason lines until their breaks were caught.
- The breaks are not left in `seam.py`.
- `run_evals.py` is copied into `evals/`. I did not copy `judge.py` or `calibrate.py`, since no judge is used.

**For the project's own tests.** `test.py` already covers several of these constrained lines. These are the constrained lines of the charter, plus the budget:
- the model sees every in-stock product
- only real, in-stock, unique ids, at most `limit`
- name, price and rating come from the catalogue
- no valid pick gives an empty list
- the reason is one line, cut to 80 characters, and an empty reason is kept
- one model call, no retry
- the blank search, nothing-in-stock and `limit` < 1 handling
- the budget of one call per search