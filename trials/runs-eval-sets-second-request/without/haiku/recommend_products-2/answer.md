The eval set is written and runs, but the seam scores below target: **0.73** on the first run and **0.77** on the second, against 0.90.

**Files** (in `evals/recommend_products/`):
- `cases.py`: a 25-product catalogue and 30 cases, each with a shopper query, optional `limit`, and expectations.
- `run.py`: calls `recommend_products` with the real model (`claude -p --model claude-haiku-5-5 --tools ""`, prompt on stdin), grades each case, prints per-case PASS/FAIL to stderr, and prints the score alone on the last line of stdout.
- `command.txt`: first line is `python evals/recommend_products/run.py`, to run from the project root.

**What the cases cover**, following the charter:
- Mechanical steps: blank query, nothing in stock, and `limit` below 1 are checked with zero model calls.
- The model sees every in-stock product and no out-of-stock one, even when the need shares no words with product names.
- No valid pick gives an empty list, including a query matching only an out-of-stock tent.
- Need-based matches, name searches, and fit-beats-fill cases where unrelated filler is a failure.
- `limit` is respected.

**Where it fails:** most failures are the model padding results with products that don't fit. Examples:
- A snow shovel query returns winter clothing, and its own reason says "We don't carry snow shovels."
- A "waterproof jacket" query adds waterproof earbuds and a speaker.
- A "usb-c cable" query adds a Lightning cable.
- A "gift for a cook" query adds a keyboard.
- A "speaker for the beach" query adds a bookshelf speaker that the reason itself calls "not portable."

The prompt in `seam.py` says "Pick up to {limit} products," which likely encourages filling to the limit. The charter says "three that fit beat five that fill," and the prompt doesn't enforce that. I haven't changed `seam.py`. Rewording that line is the obvious next experiment.

**Choices I made that you may want to change:**
- Model-called cases require a non-empty reason on every pick. The charter allows an empty reason as a fallback, so this is stricter than the charter.
- Relevance is judged by my own expectation sets (`top_in`, `any_of`, `only_in`, `none_of`). Some of these are judgement calls, such as whether a portable speaker belongs in a "big living room" search.
- Each case runs once per invocation, and the two runs differed by 2 cases. A single run is noisy at this size.

**Cost and environment:** the two runs made about 52 Haiku calls. The CLI's text output doesn't report cost, so I can't give an exact figure, but it is well under the $2 cap. The Claude CLI warned that the sign-in expires on 2026-11-09. Some of my shell commands were denied for needing approval, so I used plain commands and the file tools instead. Nothing was committed, since this directory isn't a git repository.