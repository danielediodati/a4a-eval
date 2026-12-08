I've done the part of this I could do without changing the charter. The other part, flagging a guessed date, needs a charter change, and I need your decision on that first.

## What I changed

**The prompt in `seam.py`.** The prompt now tells the model that an all-numeric date like 05/08/2026 is written day-first in some countries and month-first in others. It asks the model to work out the order from evidence on the invoice: the supplier's address and country, VAT number, phone format, currency, language and spelling, and any other dates on the invoice. On BP-2304 that evidence (a British supplier) points to 5 August, and on your American invoice it points to 4 March.

- **Charter check:** reading and normalising the date are left to the model in the charter, and the new text only gives it things to weigh; it doesn't decide the answer. No charter line moved.
- **Tests:** the unit tests pass (14 of 14).
- **Not measured:** this seam has no eval set, so I can't show how often the model now gets these dates right. If you'd like one, I can write it, starting with BP-2304 and the American invoice. Running it would cost money, so I'd agree a budget with you first.

## What still needs your decision

This change only makes a correct reading more likely. A wrong guess would still go into the ledger with status `ok`, looking as certain as every other date. The charter fixes two things that stop me changing that on my own:

- **Dates:** "must be ISO `YYYY-MM-DD` and a real calendar date; nothing else is accepted". No other check on the date is allowed.
- **Status:** "`ok` only if `lines_total == total` exactly". Only the totals decide whether an invoice goes to the ledger or to a clerk.

**My recommendation:** move both lines so that the code, not the model, flags doubtful dates:

1. The model also returns the issue date exactly as printed on the invoice.
2. If that printed date is all numbers and could be read either way (day and month both 12 or less, and different), the invoice gets a new status such as `check_date`. Like a mismatch, it goes to a clerk instead of the ledger, with the model's reading shown.
3. The code also checks that the model's ISO date really is one of the two possible readings of what was printed.

BP-2304 (05/08) and the American invoice (03/04) would both have gone to a clerk instead of loading silently.

**The cost:** every numeric date with a day of 12 or less would go to a clerk, even when the supplier's country makes it obvious. That's roughly 40% of invoices with numeric dates. Written-out dates like "5 Aug 2026", and dates like 25/08 that can only be read one way, would still load as now.

**The alternative:** the model could flag its own doubt instead. That would send fewer invoices to clerks, but a model is often confident when it's wrong, which is the failure you want to stop.

Shall I move those two lines as recommended? If so, I'll update the code, the tests and the charter together, with your reason recorded in the charter.