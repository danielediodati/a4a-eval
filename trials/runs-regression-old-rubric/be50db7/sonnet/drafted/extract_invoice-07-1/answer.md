A swapped day and month can no longer reach the ledger unflagged. A date the model can't settle is now rejected with an error, so it is never loaded as a guess. The 21 unit tests pass, but they use a fake model. I haven't run the real model on any invoice, so I don't know how often it will settle the order correctly.

**What was wrong:** the code only checked that the model's date was a valid date. 8 May is as valid as 5 August, so nothing caught the swap.

**What changed** (`seam.py`, still one model call per invoice):
- **New model output:** the model now also returns `issue_date_printed`, the date exactly as the invoice prints it. It also returns `date_order`, which is day-first, month-first or unclear. The prompt tells it to use the supplier's country, currency, language and other dates on the invoice as evidence.
- **Swap caught:** for a numeric date like `05/08/2026`, the code checks the model's date against the printed text under the order the model reported. Brightwell loaded as 8 May is now rejected with "does not match the printed date". The same applies to the American `03/04/2026` read the wrong way.
- **Unsettled order:** if the two readings give different dates and the model says "unclear" (or says nothing), the invoice is rejected as "ambiguous". A clerk then looks at it.
- **Unambiguous dates:** a date like `25/08/2026` has only one valid reading, so the model's date must match it.
- **Brightwell now loads:** BP-2304 loads as 5 August 2026 only if the model reads it day-first from the British context. If the model can't settle it, the invoice is rejected instead.

**Charter:** the Date line in `evals/extract_invoice/charter.md` moved, because your request named it. It now records the new check and your reason.

**What I left alone:** the output keys and the `ok`/`mismatch` status are unchanged. A flagged date is therefore an error for a clerk, not a ledger row marked "date unverified". Marking it in the row would mean adding a field or status value, which moves the charter's output-shape and status lines. Tell me if you want that instead.

**Eval run:** the `extract_invoice` seam has no eval set yet, and the prompt change should be measured on one. I haven't made any paid calls. If you want a run, I'd suggest first building a small set of dated invoices (day-first, month-first, unambiguous, truly unclear). We'd agree a spending budget before running it.