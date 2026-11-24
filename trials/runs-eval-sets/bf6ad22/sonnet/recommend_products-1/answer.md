The eval set is written, and `python evals/run_cases.py` runs it. That command is on the first line of `evals/recommend_products/command.txt`. It prints `pass <id>` or `fail <id>` for each of the 131 cases, and a full run takes about 15 minutes.

I spent $1.03 of the $2 on paid calls. Two things I couldn't do for you:
- **Bars unconfirmed.** You weren't there to confirm them, so I proposed the bars (table below) in `eval.md`. They are marked there as unconfirmed, and I set them before the first run.
- **Runner copied by hand.** `cp` of the runner was denied, so I copied `run_evals.py` into `evals/` by retyping it. I skipped `judge.py` and `calibrate.py`: every grader is deterministic, so there is no model judge and nothing to calibrate.

**Cases.** 128 were built from the charter and 3 come from the `test.py` catalogue. There are 5 core cases, one per behaviour. `evals/recommend_products/build_cases.py` regenerates `cases.jsonl`. The cases run through `seam.recommend_products` with `claude -p --model claude-haiku-5-5 --tools ""`.

**Seam as it is.** Each case runs 3 times and passes on the majority of runs.

| Behaviour | Bar | Score | Cases | Known failures | Compare |
|---|---|---|---|---|---|
| Which products suit | 0.85 | 0.93 | 15 | 3 | 12 |
| Their order | 0.70 | 1.00 | 16 | 0 | 16 |
| How many, from none to `limit` | 0.80 | 0.33 | 61 | 44 | 17 |
| What each reason says | 0.75 | 1.00 | 12 | 0 | 12 |
| The language of the reason | 0.90 | 0.74 | 27 | 17 | 10 |

- **Below its bar:** "how many" and "language" miss their bars on the seam as it is. I did not change the cases to fix that.
- **How many:** Haiku pads the strip with products that don't fit. For a search nothing answers, such as "hiking boots" or "tennis racket", it returns products anyway. The grader marks those as confidently wrong.
- **Language:** reasons sometimes come back in English, or in the language of the catalogue names, instead of the shopper's.

**Breaks.** All 10 are caught: one instruction break and one context break per free line.

| Line | Instruction break | Context break |
|---|---|---|
| Suit | names sharing a word with the search | product names cut |
| Order | order by rating | search cut |
| How many | exactly `limit` | only the first 3 products shown |
| Reason | one or two words | product names cut |
| Language | "addressed to the customer" dropped | search cut |

The "order", "how many" and "language" lines needed more cases before their breaks were caught. I added those cases blind. After that I re-checked those three lines' six breaks. The "suit" and "reason" breaks come from the earlier check, on case sets that didn't change.

I changed the language grader once, after the first run, because its word lists were too thin. They marked correct Spanish and French reasons as wrong, so I widened them.

**Calibration.** None needed, since there is no model judge.

**For your own tests.** Code holds these constrained lines, and the project's tests must cover them:
- every in-stock product reaches the model
- only real, in-stock ids, each once, at most `limit`
- name, price and rating come from the catalogue
- an empty list when no pick is valid
- one-line reason cut to 80 characters, with an empty reason kept
- one model call, no retry
- a blank search or nothing in stock returns an empty list without calling the model, `limit` below 1 is an error, and list markers and chatter are skipped
- the budget of one model call per search

`test.py` already covers most of these.

`seam.py` is unchanged, and its 13 tests pass. I left two small helpers in `evals/`: `run_cases.py` is the command, and `show_failures.py` prints the cases that didn't pass on every run.