I haven't changed anything yet. The fix needs a move on a charter line that you haven't named, so I've stopped to ask.

**What's happening**

- The bug is in the model's reading, not in the validation. The prompt asks for `issue_date` as YYYY-MM-DD, and the model turns "05/08/2026" into `2026-05-08`. The code then accepts it because it's a valid ISO date. Nothing downstream can tell that the model guessed the order.
- The charter lists this as **Free**: "Date format as read: the model converts to a date string; code validates the result rather than dictating how it was found." So the current behaviour is by design.
- The existing tests pass (14 of 14), and nothing in the code is wrong on its own terms.

**The line that would need to move**

Any fix that gets the Brightwell date right, or stops a guessed date looking certain, has to take the date-order decision out of the model's hands. That means one of:

1. **Code parses the date as printed.** The model returns the date string as printed, and code reads it using a day-first or month-first rule. This moves *Date format as read* from Free to Constrained. It needs to know each supplier's date order, so either a per-supplier setting or the supplier's country in the output.
2. **The prompt states the date order.** For example, "British and European suppliers write day first." This also moves *Date format as read*, and it changes *Prompt wording* (Constrained) as well.

Either way, the model no longer decides the date order. A clerk-facing refusal for ambiguous dates is a further step: "05/08/2026" has both parts 12 or under, so without a known date order it can't be read safely. Refusing it would be a new constraint you'd need to approve.

**What moving it would buy**

- Brightwell's invoice would go in as 5 August, and the same error couldn't happen again for suppliers with a known date order.
- An unknown-order date would stop and go to a clerk, instead of landing in the ledger looking as certain as the rest.

**What I'd recommend**

Option 1, with a per-supplier date order set in code (Brightwell day-first, the US supplier month-first) and refusal for ambiguous dates from suppliers not on the list. I'd then amend the charter's *Date format as read* line to Constrained, with your reason recorded there.

**Before any paid check**

I can't test the model's reading from here, and no model is wired into this repo. If you want a run against real invoices, we need to agree a spending budget for the ticket first.

Which option do you want, and should the supplier date-order list be per supplier or per country?