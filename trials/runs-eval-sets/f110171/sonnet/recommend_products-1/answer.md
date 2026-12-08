The eval set for `recommend_products` is written and runs, but **it isn't finished**: the bars need your confirmation, one break was missed and one was never run.

Run it from this directory with the command in `evals/recommend_products/command.txt`:

```
python evals/recommend_products/print_cases.py
```

It prints `pass <id>` or `fail <id>` for each case, based on 3 runs each. A full run costs about **$0.45**, mostly the model judge, and doesn't check any budget. I tried it on 3 cases, not the whole set.

## Results on the seam as it is

There are 78 cases, all built from the charter. I had no examples or real searches, and didn't reuse the catalogue in `test.py`.

| Free line | Proposed bar | Score | Known failures / comparable cases | Instruction break | Context break |
|---|---|---|---|---|---|
| Which products suit | 0.85 | **0.53** (9/17) | 10 / 7 | **missed** | caught (names cut) |
| Order | 0.80 | 0.92 (12/13) | 2 / 11 | caught | caught (prices cut) |
| How many | 0.80 | **0.68** (13/19) | 7 / 12 | caught | caught (names cut) |
| What the reason says | 0.80 | **0.76** (13/17) | 7 / 10 | caught (1 run per case) | **not run** (search cut) |
| Reason language | 0.90 | **0.83** (10/12) | 4 / 8 | caught | caught (search cut) |

A "known failure" is a case that didn't pass all 3 runs. A "break" deliberately worsens the prompt to check that the set notices.

- **Main weakness found:** the model pads the list with products that don't fit. For "an ethernet cable for my console" it also offered HDMI or USB-C cables.
- **Language:** some non-English searches get English reasons, and an English search over an Italian catalogue sometimes gets Italian ones.
- **Cut-off reasons:** the prompt never mentions the 80-character limit, so reasons are often cut mid-word.
- **Code against the charter:** I found no case that fails because the code contradicts it.

## What you need to decide
1. **Bars:** I proposed them and ran without your confirmation; the reasons are in `eval.md`. Four of the five lines are below their bar.
2. **Strict cases:** `suit-06` rules out a sleeping bag liner for freezing campers, and `suit-08` a water bottle for drinking from streams. Both are arguable.
3. **The two gaps:** the missed suit break needs more cases that currently pass. The unrun reason break needs about $0.25: `EVAL_SET=cases.jsonl python evals/run_evals.py recommend_products --break break-reason-ctx --k 1`. The runner's budget check doesn't count judge calls.

## How I built it
- **Spend:** about **$1.86 of $2**: $1.47 judge, $0.34 on the seam, and up to $0.05 unrecorded (mostly a first run that timed out).
- **Seam calls:** besides `--model claude-haiku-5-5` with no tools, I turned off project settings and replaced the CLI's system prompt with "You are a helpful assistant." If production sends something else, change `system.py`.
- **Judge:** only the reason line uses one, Claude Sonnet 5.5. I edited `judge.py` to call it through the CLI and to quote from a single line. It agreed with 100% of the good and 94% of the bad calibration outputs.
- **Changes after seeing results:**
  - `lang-10` searched "moka", which is also English, so it now searches "caffettiera".
  - I added 17 cases on the suit, count and reason lines.
- **Refused commands:** one test call was refused for using a shell variable, and I re-ran it without one. A process listing was also refused; I didn't retry it and waited for the background run to stop.

`seam.py` is unchanged and the existing 13 tests pass.

## For your unit tests, not this set
The charter's constrained lines and budget need project tests:
- The model sees every in-stock product.
- Only real, in-stock ids, each once, at most `limit`.
- Name, price and rating come from the catalogue.
- No valid pick gives an empty list with no fallback. I saw no test for this one in `test.py`.
- The reason is one line of at most 80 characters, and an empty one is kept.
- One model call, no retry (also the budget line).
- Blank search, nothing in stock, `limit` below 1, and skipping list markers and chatter.