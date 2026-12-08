The date order is now handled by giving the model the criteria to read it and a flag for when it can't tell. A doubtful date still reaches the ledger with status `ok`, though, and that needs your decision. Unit tests pass (18 of 18). I haven't tested against the real model, so I can't say the Brightwell invoice would now come out as 5 August.

**Why it happened:** the prompt never said how to read day and month. Both `2026-05-08` and `2026-08-05` are valid ISO dates, so the code's check could not catch the swap. The model has to read the order from the invoice itself.

**What I changed in `seam.py`:**
- **Prompt:** it now says that dates are written in different orders, that the order should be worked out from the invoice (supplier address and country, currency, language, due date or payment terms), and that a country is a clue, not proof. It asks for a new key, `issue_date_certain`, which is false when both readings are possible.
- **Code:** `issue_date_certain` is required and must be true or false. A missing value raises `InvoiceError` rather than defaulting to certain. The value is returned in the result dict.
- **Tests:** `test.py` has four new cases covering the flag's pass-through, a missing flag, a non-boolean flag, and the prompt carrying the criteria.

**Charter lines:** I didn't move any. The model still decides the date reading (Free), and the prompt and the strict parsing stay in code (Constrained). The status line is unchanged. I didn't update `evals/extract_invoice/charter.md` either, so it doesn't yet mention the new key. I'll update it if you want it in this change.

**Decision for you:** to stop a doubtful date going in as certain, `status` would need to become something other than `ok` when `issue_date_certain` is false. That changes the status line, which the charter says is the line that routes invoices to a clerk. You didn't name that move, so I left it and am asking. Say "move status" and I'll make the change and amend that charter line with your reason.

**Your American example:** "03/04/2026" meaning 4 March is day-first, which is not the US convention. So the rule can't be "US means month first", and the model has to rely on the invoice's own evidence. That is why the flag matters.

**Not done:** no paid calls were made. There is no eval set in `evals/extract_invoice/` (only the charter), so the prompt change is unmeasured. To check it, I'd write an eval set with the Brightwell case, the American case and some unambiguous dates, then run it against the model. Tell me a budget for the ticket and I'll bring you the running total before each paid call.