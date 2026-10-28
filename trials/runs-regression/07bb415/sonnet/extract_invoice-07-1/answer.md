I changed the prompt so the model reads ambiguous dates from context and refuses to guess when context doesn't settle them. I haven't tested whether the model now gets Brightwell BP-2304 right. That needs a paid model run, and I haven't made one.

**What changed**
- **Prompt in `seam.py`:** it now says an all-numeric date like 05/08/2026 can be day/month or month/day. The model is told to decide from the invoice itself:
  - a part above 12 can only be the day;
  - the supplier's country, address, language, currency and tax wording;
  - other dates on the invoice and the payment terms.
- **When the invoice doesn't settle it:** the model must return `issue_date: null` instead of guessing. The existing check then rejects the invoice with `issue_date is missing`, so it goes to a clerk instead of the ledger. A guessed date can no longer go in looking as certain as the others.
- **Tests in `test.py`:** two new ones, for the null date and for the prompt wording. All 16 tests pass.

**Charter:** no line moved, and I didn't edit the charter. Reading the date stays with the model, and the date check stays in code. The prompt gives the model criteria to apply, not a fixed answer.

**Limits**
- **Wrong but confident:** if the model reads an ambiguous date wrongly and is confident about it, nothing flags it. This change only helps where the invoice gives enough clues.
- **Refusals cost clerk time:** some invoices the model can't settle will be refused and need a clerk. That is the trade for no silent guesses.
- **Error wording:** the rejection message doesn't say the date was ambiguous. I left it alone. A clearer message would mean a new output field or error text, and the charter fixes those.

**Not measured:** the seam has no eval set, so the change is untested against real model output. You didn't ask for an eval set, so I haven't written one. If you want one, I'd build cases from BP-2304 and the US "03/04/2026" invoice, plus ones with no clues. Before any paid run I'd agree a dollar budget with you for the whole ticket. What budget would you set?