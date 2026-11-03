Products with no reason no longer show in the strip. The Aria example now shows only the Aria headphones, and the Pico earbuds and the 2 m cable are left out. All 16 unit tests pass.

**Line that moved:** the charter's "Missing reason" line said a pick with no reason is kept with an empty one. Your request names that move, so the charter now says it is dropped. A dropped pick doesn't count toward the limit. I also updated the charter's Output line and the Free "wording" line, which described what code checks, and the matching sentence in `README.md`.

**Changes:**
- `seam.py`: after trimming and collapsing the reason, a pick with an empty reason is skipped.
- `test.py`: the old test that expected an empty reason now expects the pick to be dropped. I added tests for a blank reason, for a dropped pick not using up the limit, and for the Aria example.
- `evals/recommend_products/charter.md` and `README.md`: updated as above.

**Things to know:**
- The model may still often leave reasons out, so the strip can now show fewer than three products. Your request allows this ("a strip that didn't leave me wondering").
- I did not change the prompt. Asking the model more firmly for a reason on every line could mean fewer drops, but that changes the seam's prompt, and this seam has no eval set. Testing it would need a paid run, which needs your approval and a budget first.
- If the model gives one product two lines and the first has no reason, the second line is not used, because the first occurrence decides. This follows the existing "first occurrence only" rule.
- No new seam was created and nothing paid was run.
- The folder is not a git repository, so I haven't committed anything.