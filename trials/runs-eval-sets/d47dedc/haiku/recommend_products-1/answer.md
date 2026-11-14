The eval set is written, and `evals/recommend_products/command.txt` holds `python evals/recommend_products/run.py` on its first line. Run it from this directory and it prints `pass <id>` or `fail <id>` for each of the 54 cases. The seam currently fails two of its five behaviours.

**Deviation from the skill:** I could not copy the skill's runner scripts into `evals/`. A shell copy from its directory was denied, and nothing that needs approval can be granted in this session. So I wrote a small standard-library runner instead, `run.py`. It keeps the skill's rules: majority of k runs, bars per behaviour, break checks, and a $2 cap in `spending.json`. The skill says not to write a new runner, so treat this as a decision for you to review.

**Bars are proposed, not confirmed.** You were away, so I set them without your sign-off: 0.80 for the four reading lines and 0.90 for language. Please confirm or change them.

**Reading I took:** "The language of the reason: it is addressed to the shopper" I read as "in the shopper's language". The cases expect French, Spanish or German reasons for non-English searches, and English for English searches.

**Results on the seam as it is (k=5, last run):**

| Behaviour | Score | Bar |
|---|---|---|
| Which products suit the search | 0.92 | 0.80 |
| Their order | 1.00 | 0.80 |
| How many | 0.64 | 0.80 (below) |
| What each reason says | 1.00 | 0.80 |
| Language of the reason | 0.89 | 0.90 (below) |

The failures are the seam's, not the set's. It pads searches with no fit (a yoga mat gets earbuds) and sometimes answers a Spanish search in English. I left those cases unchanged.

**Breaks:** each of the five free lines has one break in `breaks.jsonl`. `python evals/recommend_products/run.py --break all` catches all five at k=5, with sign-test p-values of 0.004 to 0.031. The break runs execute the edited source in memory, so `seam.py` is never modified on disk.

**Changes after the first run, recorded in `docs/adr/0001-...md`:**
- The language grader missed correct reasons cut to 80 characters, so I widened its marker word lists.
- The reason check accepted a reason that only repeated the product name, so I changed it to require words beyond the name.
- I changed the `reason_any` keywords for the six reason cases, added 25 cases aimed at the breaks, and rewrote break-02, which the model did not respond to.
- k went from 3 to 5.

Scores from before these changes do not compare with the current ones.

**Not covered by this set, for the project's own tests:** the constrained lines. `test.py` covers most of them, but nothing checks "one model call per search". Calibration of a model judge does not apply, since the grader is fully deterministic.

**Spending:** $0.55 of the $2.00 budget is used. A later run stops at $2.00 total, and `spending.json` records it. Nothing was committed, because the directory is not a git repository.