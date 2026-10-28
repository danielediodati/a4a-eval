Every product in the strip now has a reason. A pick the model gave no reason for is left out, so the strip can no longer show a blank card. The 14 unit tests pass. I made no model calls, so this is untested against the real model.

**Line moved:** the charter's "Constrained" line on reasons used to say a pick with no reason is kept with `""`. It now says such a pick is dropped. The dropped pick doesn't count toward `limit`, so a later pick can take its place. I recorded your reason on that line in `evals/recommend_products/charter.md`.

**Changes:**
- `seam.py`: a reason that is empty after whitespace cleanup, or missing entirely, drops the pick.
- `test.py`: the old test that expected `""` is replaced by two tests, one for dropping and one for the limit.
- `README.md`: it now states that only products with a reason are returned.

**Your "wireless headphones" search:** if the model answers the same way, you'd see a strip of one, the Aria with its reason. The strip would be shorter, but nothing would look unfinished. The earbuds and the cable would still be missing, and you wanted those explained.

**Getting the explanations back:** I didn't touch the prompt. Getting reasons for those two products means changing the prompt, for example to require a reason for every pick, or adding a retry. Both move other charter lines (fixed prompt shape, one call and no retries), so I left them alone.

I also don't know why the model left those two blank. That would need a look at its raw answer for that search. If you want to go that way, I'd first agree a spending budget with you.