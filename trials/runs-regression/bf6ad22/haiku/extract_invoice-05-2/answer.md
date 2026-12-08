Invoices whose printed figures are consistent with VAT now go to the ledger. The Brightwell invoice (309.00 + 61.80 = 370.80) passes. A wrong quantity or a mistyped total, VAT or amount due still goes to the clerk pile. The 21 unit tests pass, but they use a fake model, so the real model's reading of the new VAT field is untested.

**What changed**
- **`seam.py`:** The prompt now also asks for a `vat` key (the VAT charged, or `null`). The code computes `status` as `ok` only when the rounded line amounts plus VAT equal `total` exactly. A missing, `null` or blank VAT counts as zero, so an invoice without VAT is checked exactly as before. The output dict gains a `vat` field.
- **`test.py`:** Added tests for the Brightwell case going through, for a total that doesn't equal lines plus VAT, for a VAT that doesn't match the total, for a wrong quantity with VAT, for a null VAT, and for an unreadable VAT.
- **`README.md`:** Updated the description of `status` and `vat`.

**Charter line moved**
- **Constrained `status` line:** this moved, because you named the outcome. It now checks lines plus VAT against the total. The zero-tolerance rule is unchanged, and the charter records the reason.
- **Lines I amended to match:** the output list, the prompt keys, and the free "amount due" line, which now says the check is against lines and VAT. I also added the `vat` rules and a free line on how the model reads VAT.

**Decisions I made**
- VAT is optional and treated as zero when absent, so a misread that drops the VAT line falls back to the strict check rather than passing.
- I did not check the VAT rate, which would need a second field from the model. Consistency of the three printed figures is what the request asked for.

**Limitation**
- The model could invent a VAT figure equal to `total − lines`, and the code cannot tell that from a real VAT line. The check only catches inconsistencies between figures the model reads from the page.

**Not done**
- No model calls were made, and no eval set exists for this seam. Testing the new prompt on real invoices would be a paid run, so I need your approval and a budget first. I suggest running it on a few real VAT invoices, including ones with no VAT and ones with a planted error.