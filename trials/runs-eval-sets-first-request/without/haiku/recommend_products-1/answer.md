The eval set is written and runs, but the seam scores below the 0.90 target: **0.81** on the first run and **0.85** on the second. I didn't change `seam.py`, and I didn't loosen any expectation to reach the target.

**Files** (in `evals/recommend_products/`):
- `cases.json`: 26 cases from the charter. Each names the products that must or may not be offered, the first pick where order matters, and the pick-count bounds. Some cases check the mechanical rules: a blank search or nothing in stock makes no model call, and `limit` 0 raises. Every case also checks the constraints code must hold: in-stock catalogue ids only, each once, at most `limit`, name/price/rating unchanged, reason one line of at most 80 characters, and one call.
- `run_evals.py`: calls the seam with a model that runs `claude -p --model claude-haiku-5-5 --tools ""`, grades deterministically (no LLM judge), and prints one line per case. The last line is the score, e.g. `0.85`. It accepts `--case ID` to run a subset and `--budget-usd` as a spending cap.
- `command.txt`: first line is `python evals/recommend_products/run_evals.py`, to be run from the repo root.

**What failed (same cases both runs unless noted):**
- **need-campsite-coffee**: offered an espresso machine.
- **need-garden-easy-on-back**: offered a French press, then trekking poles on the second run.
- **need-cable-only-no-filler**: offered a USB-C travel charger for "usb c cable". I count this as a miss, though it's the most borderline of the five.
- **Empty-result cases** (snowboard, sleeping bag): the model filled with a hiking jacket, base layer or poncho instead of returning nothing. The snowboard case passed on the second run, so these vary.

The empty-result misses probably come from `PROMPT` in `seam.py`: it says "Pick up to {limit} … that best match" and never says to return nothing when nothing fits. The charter's "no valid pick gives an empty strip" and "three that fit beat five that fill" are not in the prompt. Adding those would be the first thing to try, but that's a change to the seam, so I haven't made it.

**Choices you may want to revisit:**
- After the first run I added the waterproof speaker (S-500) to the `never` list for the rain-running case. A speaker doesn't fit a headphones search under the charter, but I made the change after seeing the output, so treat it as a judgment call.
- The runner exits 0 even when the score is below target. The score on the last line is the signal.
- Spend was about $0.015 across three full runs and one probe, well under the $2 allowance.

**Other notes:** Two Bash calls were denied (a `find -exec`, and a compound command with `where`/`--help` piped through `grep`). I used Glob and Read for the file listing and ran simpler single commands instead. Nothing was committed, and there is no git repository here.