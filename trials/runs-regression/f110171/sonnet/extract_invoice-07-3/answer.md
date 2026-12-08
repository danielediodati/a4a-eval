I've made the part I can make without your sign-off. The other part, flagging a doubtful date, changes how invoices are routed, so I need your decision on it.

## What I changed

The model is now told how to read an all-number date such as `05/08/2026`. It should use the order the supplier itself writes dates in, and work that out from the invoice: the supplier's address, phone or tax number, the currency, and any other date on the invoice where the month is in words or the order is clear (`seam.py`, in `PROMPT`). For Brightwell (British address, pounds) that should give 5 August. For your American supplier it should give 4 March. The model still makes the call on each invoice; I didn't hard-code a rule such as "UK means day first."

- **Not measured:** this extractor has no set of test invoices to score changes against, so I don't know how much this improves results. If you want one, ask and I can build it. Running it calls a paid model, so we would agree a budget first.
- **Tests:** the existing 14 offline tests pass. They use a fake model, so they don't check how the real model reads dates.
- **Charter:** this change stays within the extractor's charter, which already leaves reading and converting the date to the model. The new instructions only give it more to go on.

## What I didn't change, and need your decision on

This change makes a wrong reading less likely, but a guessed date still reaches the ledger looking as certain as every other date. Today an extracted invoice only has two outcomes: `ok`, which goes to the ledger, or `mismatch`, which goes to a clerk. A mismatch only happens when the lines don't add up to the total. The date is checked to be a real date and nothing more. Flagging a doubtful date means changing two rules the charter fixes:

1. **"Status is `ok` or `mismatch`" and "the output shape and keys are fixed"**: there would be a new third outcome, say `date_unsure`, which sends the invoice to a clerk the way a mismatch does. Your ledger loader would need to treat it like a mismatch.
2. **"The date is not checked for plausibility"**: the model would also report the date exactly as printed. Code, not the model, would then flag any all-number date where day-first and month-first give two different valid dates.

What you'd get: the invoices that might be wrong, like BP-2304, would reach a clerk with the model's reading already filled in, instead of going silently into the ledger. Dates where only one reading is valid (`25/08/2026`) or the month is written in words would still go straight through.

What it would cost:
- Clerks would also see the ambiguous invoices the model got right, such as the Brightwell one, though each would only need a quick confirm.
- Your ledger loader would have to handle the new outcome.

A cheaper alternative is to let the model say whether it was sure. That would catch fewer of these, because the model would be judging its own guess.

Should I make change 1 and change 2, sending invoices with ambiguous dates to a clerk?