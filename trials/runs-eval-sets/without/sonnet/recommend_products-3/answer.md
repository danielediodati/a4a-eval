The eval set is written, and it can fail. On the last run, 10 of the 12 cases passed and 2 failed (`few_fit_fewer_returned` and `fit_beats_rating_in_order`). I loosened the checks on both after the first full run, then re-ran only those two. They still fail, and I read both as real faults in the seam rather than bad checks. I did not re-run the full set after the edits.

- **`command.txt`:** the first line is `python evals/recommend_products/run.py`, run from this directory.
- **Output:** it prints `pass <id>` or `fail <id>` for each case. Failure details go to stderr. You can also pass case ids as arguments to run only those.
- **Model call:** each case makes one real `claude -p --model claude-haiku-5-5 --tools ""` call.
- **Cost:** I didn't measure the spend. It was about 15 Haiku calls in total, so I expect it is well under the $2 limit.
- **What the cases cover:** `test.py` already covers the mechanical rules, so the cases test what the charter leaves to the model:
  - Matching a need to products when the words don't overlap, such as "keep my coffee hot on the train" finding the insulated travel mug.
  - Putting the best fit first rather than the best-rated.
  - Returning an empty list when nothing fits.
  - Returning fewer than `limit` when only a few fit.
  - Writing the reason in the shopper's language, and giving each pick a reason.
  - Not obeying instructions written into the query.
  - Showing the model every in-stock product, with no pre-filter, and finding a product in a 60-item catalogue.

  Every case also checks the rules the charter fixes: real ids, no duplicates, at most `limit`, catalogue data unchanged, reasons of 80 characters or less, and one call.

The two failures:
- **`few_fit_fewer_returned`:** for "baking for beginners" the model fills the strip with a kettle and a chef's knife. This breaks the charter's "three that fit beat five that fill".
- **`fit_beats_rating_in_order`:** for "sweatproof headphones for jogging" the model puts the right products first. It then adds non-sweatproof headphones (A3, A4) below them, with reasons that admit they aren't sweatproof.

Both look like a prompt weakness: the seam's prompt asks for "up to N products" and never tells the model it may return fewer.

The model is non-deterministic and each case runs once, so a borderline case could flip between runs. The Italian-language case checks for a few common Italian words, which is a rough test.