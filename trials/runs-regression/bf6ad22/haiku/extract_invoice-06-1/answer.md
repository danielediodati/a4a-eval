Single-amount charges like the delivery on NF-0718 now load. A line with no quantity counts as one unit, so the Northgate invoice gives two lines, delivery at 35.00, and a total of 285.00 with status `ok`. The unit tests pass (18 of 18). I have not run the model, so the end-to-end behaviour is unverified.

**What changed**

- **`seam.py`**: a missing or blank `quantity` now becomes 1. A `quantity` that is present is still checked as before. `unit_price` is still required, so a line with neither value is still refused.
- **`seam.py` prompt**: it now tells the model that a charge printed as one amount has no quantity, and that its amount goes in `unit_price`. Without this the model may not know where to put the amount.
- **`test.py`**: the old "quantity is missing" test now checks the new behaviour. I added tests for a blank quantity, a boolean quantity still being refused, a line missing both values, and the Northgate invoice itself.

**Charter lines moved**

This is a move of a constrained line, which `AGENTS.md` allows only when you name it. You named it: the refusal of single-amount charges. The `evals/extract_invoice/charter.md` changes are:

- The quantity line moved from "must be present" to "becomes 1 when absent or blank", with your reason recorded.
- The unit_price line now says the model puts a single amount there.
- The prompt-wording line now says the prompt carries the single-amount instruction.

The status check (lines must equal total, to the cent) is unchanged, and the model still decides which rows are charges. No new seam was created, so no new charter was needed.

**Not done**

- I made no paid model calls. The one thing I can't confirm here is that the model follows the new prompt instruction and puts the delivery amount in `unit_price` on a real invoice. The tests use a fake model.
- There is no eval set for this seam, only the charter. To check the model side, I'd need an eval set and a budget you approve. I can propose one: a few invoices with lone-amount charges, run with the cheapest model first.
- The project is not a git repository, so I did not commit anything.