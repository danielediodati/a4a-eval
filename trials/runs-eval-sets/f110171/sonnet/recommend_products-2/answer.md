The eval set is built: 67 cases, and all 10 deliberate breaks of the seam were caught. On the current seam, two of the five behaviours are below their bar. The command, run from this directory and also on the first line of `evals/recommend_products/command.txt`, is:

```
python evals/print_cases.py
```

It prints `pass <id>` or `fail <id>` for every case. I ran it once at the end, and the project's 13 tests pass.

**You haven't confirmed the bars.** I proposed them before the first run, with reasons in `evals/recommend_products/eval.md`, so please check them.

| Behaviour (free line) | Bar | Score: last full run / final command | Known failures / cases that compare | Instruction break | Context break |
|---|---|---|---|---|---|
| Which products suit | 0.85 | 0.91 / 0.91 | 1 / 10 | caught: pick by rating | caught: product names cut |
| Their order | 0.80 | 1.00 / 1.00 | 0 / 12 | caught: order by rating | caught: search cut |
| How many | 0.75 | **0.55 / 0.55** | 10 / 12 | caught: always fill the limit | caught: search cut |
| What each reason says | 0.75 | 0.89 / 0.89 | 2 / 7 | caught: ask for a slogan | caught: search cut |
| Language of the reason | 0.90 | **0.69 / 0.85** | 6 / 7 | caught: ask for English | caught: search cut |

A "known failure" is a case that didn't pass all three of its runs on the unchanged seam; it still counts in the score, but not when comparing versions.

**What the seam gets wrong**
- **It pads the strip.** A search for "webcam" returns the webcam plus a gaming mouse, a desk lamp and more. When nothing at all matches, it does return an empty list. The prompt never says that fewer picks are better, which is the first thing I'd try.
- **It often answers in English** to non-English searches. This varies a lot between runs, so don't read much into a single language score.

I found no case where the code itself contradicts the charter.

**The cases and graders**
- All 67 are built from the charter and made-up catalogues, as there were no examples or real search logs. Add real searches when you have them.
- Four behaviours are checked by code. The language check is a heuristic based on common words and alphabets.
- Reason quality is judged by Claude Sonnet 5.5. The judge agreed on all 15 calibration cases, but I wrote those and they are fairly clear-cut.
- I added 8 "how many" cases after both breaks on that line first fell one short.
- The language breaks only just passed (5 cases lost, the minimum). The other lines' breaks were run before those 8 cases were added; their own cases didn't change.
- The seam can't ask the shopper a question, so no case tests asking instead of guessing.

**Setup choices to check**
- Both models are called through `claude -p` with no tools or settings. The seam's calls also use a minimal system prompt, "You are a helpful assistant.", instead of Claude Code's own.
- I changed the copied `evals/judge.py` so it can call Claude this way.
- A check for a local judge server was denied by permissions, and I didn't retry it.

**Cost:** about $1.78 of your $2, roughly $1.30 of it the judge.

Each further run of the command costs about $0.22. The runner's budget file (`evals/spending.json`) counts only the Haiku calls, so it won't stop judge spending. Judge costs are logged in `evals/judge_costs.jsonl`.

**For the project's own tests**
The eval set doesn't cover these charter lines:
- The model sees every in-stock product, with no pre-filtering.
- Only real, in-stock ids are returned, each once, at most `limit`.
- Name, price and rating come from the catalogue.
- No valid pick gives an empty strip, with no fallback list.
- The reason is one line cut to 80 characters, and an empty reason is kept.
- There is one model call, with no retry.
- The mechanical steps: blank search or nothing in stock, `limit` below 1, and skipping list markers and chatter.
- Budget: one model call per search.

`test.py` already appears to cover much of this, though I didn't check it line by line.