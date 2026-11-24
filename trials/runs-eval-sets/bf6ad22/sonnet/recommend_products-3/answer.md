The eval set is written, and its command is on the first line of `evals/recommend_products/command.txt`: `python evals/run_cases.py`. It prints `pass <id>` or `fail <id>` for each case. The runner's own report goes to stderr, so stdout holds only those lines.

The set is finished, but three behaviours are below their bars on the seam as it stands. The five bars are my proposals, because you weren't there to confirm them. I fixed them before the first run and haven't lowered any since.

I spent $1.16 of the $2 on calls. At about $0.10 per run of the command, the remaining ~$0.84 covers roughly eight more runs. The runner refuses to start once the budget is spent, so raise it with `--agree-budget` if you want more.

**Cases:** 103 in total, 4 from the `test.py` fixture catalogue and 99 built from the charter. You gave no examples of your own.

**Per behaviour** (k=3 runs per case, last run on the seam as it is):

| Behaviour | Bar | Score | Known failures | Cases that compare | Instruction break | Context break |
|---|---|---|---|---|---|---|
| Which products suit the search | 0.85 | 0.89 | 6 | 12 | caught | caught |
| Their order | 0.80 | 0.89 | 3 | 15 | caught | caught |
| How many, from none to `limit` | 0.80 | **0.51** | 19 | 18 | caught | caught |
| What each reason says | 0.80 | 1.00 | 0 | 14 | caught | caught |
| The language of the reason | 0.90 | **0.88** | 3 | 13 | caught | caught |

- **How many:** Haiku fills the list with weak alternatives, even for a search like "an electric kettle". For searches nothing in the catalogue matches, it often still returns something. This is real seam behaviour, not a grader error.
- **Language:** Haiku often writes the reason in English when the search is in German, Italian or Portuguese. The prompt only says "addressed to the customer".
- **Suit-search break:** the instruction break is caught only just (p=0.031), on five cases.
- **Failures from code vs charter:** none. The code doesn't contradict the charter on any free line.

**Corrections and judgement calls:**
- I corrected one label (`suit-02`) that called a speaker irrelevant for falling asleep.
- I added cases to lines whose breaks were first missed. I didn't make any break cruder.
- I made the `reason-*` cases require at least five words, so a one-word label doesn't pass.

**Graders:** all are deterministic code (ids, order, counts, attribute terms, language word lists and scripts). There is no model judge, so there was nothing to calibrate. I haven't deliberately fed the graders a bad output to see them fail. The 10 breaks did make cases fail, but that shows the cases catch a worse prompt, not that each grader rejects a bad output by itself.

**Constrained lines for the project's own tests:**
- The model sees every in-stock product.
- Only real, in-stock ids, each once, at most `limit`.
- Name, price and rating come from the catalogue.
- No valid pick gives an empty list.
- The reason is one line, cut to 80 characters, and an empty reason is kept.
- One model call, no retry.
- The mechanical steps (blank search, nothing in stock, `limit` below 1, list markers and chatter).
- The budget of one model call per search.

`test.py` already covers most of these. I didn't write any tests.

I added the runner files `run_evals.py`, `judge.py` and `calibrate.py` to `evals/`, and `run_cases.py` is the wrapper behind the command. `seam.py` is unchanged: the runner put each break back.