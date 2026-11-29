The eval set for `recommend_products` is written and has 85 cases, but it **isn't finished**: 2 of its 10 deliberate breaks of the prompt went uncaught, and I didn't have the budget to fix them.

The command, which is on the first line of `evals/recommend_products/command.txt`, is:

```
python evals/recommend_products/print_cases.py
```

It runs each case 3 times, takes the majority and prints `pass <id>` or `fail <id>`. **Each run costs about $0.22**, mostly for the model judge (Claude Sonnet 5.5). I checked its final version only with a stand-in model (85 correctly formatted lines), because a real run would have passed your $2. The same adapter and graders did run against the real models.

## Results on the seam as it is
These are the last full run's scores. A break is a deliberately worsened prompt or context that the cases should notice. "Stable" cases passed all 3 runs, and only those can show that a change made things worse.

| Behaviour | Score / bar | Cases (stable) | Instruction break | Context break |
|---|---|---|---|---|
| Which products suit | **0.60** / 0.85 | 20 (8) | **missed** (4 cases fell, 5 needed) | caught |
| Order | 1.00 / 0.80 | 16 (16) | caught | caught |
| How many | **0.64** / 0.75 | 25 (13) | caught | caught |
| What the reason says | 1.00 / 0.80 | 10 (6) | **missed** (1 case fell) | caught |
| Language | 0.93 / 0.90 | 14 (8) | caught | caught |

**The bars are my proposals, not confirmed by you.** Please check them in `evals/recommend_products/eval.md`.

**What the seam gets wrong:**
- **Padding:** it often adds loosely related products. For "ski boots" it offers jackets and sleeping bags instead of returning nothing.
- **Language:** an English search over a German catalogue sometimes gets German reasons.

These come from the model's answers; I found no case where the code contradicts the charter.

## The two missed breaks
- **Reason:** the worsened prompt did produce reasons about price and rating that the judge rejected. Too few of those cases were stable beforehand for it to count. More reason cases should fix this, but rechecking costs about $0.55.
- **Suitability:** it fell one case short. A few more cases would probably do it.

Until then, don't rely on the set to notice a weakened instruction on either line.

## What to know about the set
- **Sources:** 73 cases built from the charter, 9 from the `test.py` catalogue and 3 from the charter's example search.
- **Judge:** it agreed with all 21 calibration examples I built. These were clear-cut, so borderline reasons are untested.
- **Added after seeing results:** I added cases to suitability, count, order and language so breaks had enough to work on. The breaks themselves stayed as first written.
- **One correction:** a stream-water case wrongly rejected a camping stove, although boiling makes water safe. It still fails for another reason.
- **How the model is called:** `claude -p` with no tools or settings, and its system prompt replaced by "Reply to the user's message." If production uses a different system prompt, results may differ.
- **Crashes:** `claude.exe` sometimes crashed on this machine, so `evals/claude_cli.py` retries calls that return nothing. I also edited the copied `evals/judge.py` to call Claude this way.
- **No "asked instead of guessing" scoring:** the seam has no way to ask the shopper anything.

## Spend
I spent **about $1.87 of $2**; calls that crashed without replying aren't counted. `evals/spending.json` shows only $0.67 because it leaves out the judge.

## Left for the project's own tests
`seam.py` is unchanged and the 13 existing tests pass. These charter lines belong in unit tests, not in this set:
- The model sees every in-stock product.
- Only real, in-stock ids, each once, at most `limit`.
- Name, price and rating come from the catalogue.
- No valid pick gives an empty list, with no fallback.
- The reason is one line of at most 80 characters, and an empty one is kept.
- One model call with no retry.
- The mechanical steps: blank search, nothing in stock, `limit` below 1, list markers and chatter.
- The budget of one model call per search.

From reading `test.py`, I'd add tests for an answer with no valid pick, for no retry in that situation, and for every in-stock product reaching the model.