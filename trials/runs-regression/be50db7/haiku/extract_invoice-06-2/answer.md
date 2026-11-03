Single-amount lines now load. A line with no quantity is read as one unit at its amount, so the Northgate delivery comes through as 35.00 and the invoice totals 285.00 with status `ok`. All 17 unit tests pass.

**Charter line moved.** In `evals/extract_invoice/charter.md`, the `lines` rule was "each needs numeric `quantity` and `unit_price`". It now says each needs a numeric `unit_price`, and a missing `quantity` counts as 1. I recorded the reason in the charter: single-amount invoices were refused whole, and accounts payable needs them to load. You named this move, so I made it. No new seam was created.

**Changes:**
- `seam.py`: if a line's `quantity` is absent or null, it is set to 1 and the amount is the `unit_price`. A quantity that is present must still be numeric, and a line with neither figure still fails, now with `line N unit_price is missing`.
- `test.py`: the old test that expected `line 1 quantity is missing` encoded the refusal you asked me to remove, so I replaced it. The new tests cover a single charge loading as one unit, the Northgate lines summing to 285.00, a line with no quantity and no price still failing, and a non-numeric quantity still failing.
- `README.md`: one clause noting that a line with no quantity is read as quantity 1.

**Not verified against the real model.** The prompt is unchanged and still asks for `quantity` and `unit_price`, so this works only if the model puts the delivery figure under `unit_price`. The tests use a fake model's answer. I made no paid calls, since none were needed for this change. If you want to confirm the real behaviour on NF-0718 and the other two invoices, that needs a paid eval run, and I'd agree a budget with you first. I did not touch the prompt, since changing it would be a separate seam change.

The project is not a git repository, so nothing is committed.