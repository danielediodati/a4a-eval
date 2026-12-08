I wrote the eval set for `recommend_products`: 81 cases across the five free lines of the charter. Run from this directory, the command prints one `pass <id>` or `fail <id>` line per case. It is on the first line of `evals/recommend_products/command.txt`:

```
python evals/recommend_products/run.py
```

Each case runs 3 times and takes the majority. `--verbose` adds per-behaviour scores and the failing outputs on stderr. `--selftest` checks the graders for free, and `--break all` runs the breaks. Total spend was about $0.34 of the $2.

All 81 cases come from "built from the charter". You gave no examples and the project has no fixtures.

| Free line | Cases | Score on the seam as it is | Proposed bar | Break |
|---|---|---|---|---|
| Which products suit the search | 12 | 12/12 | 0.90 | caught: 6 cases pass→fail, none fail→pass |
| Their order | 18 | 17/18 | 0.80 | caught: 8 pass→fail |
| How many | 22 | 9/22 | 0.80 | caught: 9 pass→fail |
| What each reason says | 9 | 7/9 | 0.80 | caught: 5 pass→fail |
| The language of the reason | 20 | 12/20 | 0.85 | caught: 12 pass→fail |

- **Bars are unconfirmed.** You were away, so I fixed these before seeing any score and noted in `eval.md` that they are not yet confirmed.
- **Two bars are not met today.** "How many" (0.41) and "The language of the reason" (0.60) both fail on the seam as it is, and I left those cases failing.
  - **How many:** the prompt never says to return none or fewer when little fits. Haiku fills the strip, for example five kitchen items for "birthday cake recipe book", or headphones for "gaming console".
  - **Language:** the prompt never says to reply in the shopper's language, so Haiku often answers French or German searches in English.
- **I changed cases after the first run, before the breaks.** The first breaks run missed four lines. I added cases to those lines and tightened the reason checks, which had accepted a bare product label like "Sweatproof sport earbuds". Those were weak checks, not cases the model got wrong. Scores from before that change are not comparable.
- **Graders are deterministic, with no model judge.** They check ids, counts, a regex on the reason, and a word-list language check. `--selftest` passes 25 checks, each grader both failing a violating output and passing a good one. The reason check is a keyword proxy for "says how the product meets the need", so it is coarse. The language check only covers Italian, French, Spanish, German and English.
- **No "confidently wrong" double count.** The set and runner count each case once. Handing back products where none fit is just a plain failure here.
- **Breaks apply in memory only.** `seam.py` was never modified. The breaks are in `breaks.jsonl`.
- **For your project's own tests:**
  - the model sees every in-stock product, with no pre-filter;
  - only real, in-stock ids, each once, at most `limit`;
  - name, price and rating come from the catalogue;
  - no valid pick gives an empty list with no fallback;
  - the reason is cut to 80 characters and an empty reason is kept;
  - one call with no retry, which is also the budget of one call per search;
  - a blank search or nothing in stock returns empty without calling the model;
  - `limit` below 1 is an error;
  - list markers and chatter in the answer are skipped.

  Most of this is already in `test.py`. Two items there are untested: name, price and rating coming from the catalogue, and the single call with no retry.
- **Skill deviations:** I wrote my own compact runner, `run.py`, instead of copying the skill's three scripts, because you asked for `pass <id>` / `fail <id>` output. `spent.json` tracks spending, and the run refuses past $2.

Everything is in `evals/recommend_products/`:
- `run.py`
- `cases.jsonl`
- `catalog.json`
- `breaks.jsonl`
- `eval.md`
- `command.txt`