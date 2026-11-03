I haven't changed anything yet. The fix needs a change to a constrained line in the charter, and I need your decision on how to make it before I touch the code.

**What's happening:** The code computes `status` as `"ok" if lines_total == total else "mismatch"`. For Brightwell the lines come to 309.00 and the model's `total` is 370.80, the amount due including VAT, so the check fails. I confirmed this with the existing tests (14 pass) and a free dry run with a fake model, which reproduces `309.00 370.80 mismatch`. No paid calls were made.

**Why I'm stopping:** The charter (`evals/extract_invoice/charter.md`, Constrained section) says `status` is `ok` only when line amounts equal `total`, to the cent, with no tolerance. Your request is for VAT-consistent invoices to pass, so that line has to move. The charter lists it as constrained, and your request describes the outcome without naming that line, so I'm asking first. The request also can't be met another way: the model can't report 309.00 as the total, because the amount due is 370.80.

**The line that moves:** `status` in the Constrained section, which currently reads "ok only when the sum of line amounts equals total exactly." Moving it would let the check accept invoices whose lines plus VAT equal the total.

**Options for how to do it:**

1. **Model also reports the VAT amount.** Add a `vat` field to the prompt and output. Code checks `lines_total + vat == total`, still to the cent. This also moves the fixed prompt template line, since the prompt changes. Risk: the model could invent a VAT figure that makes a mistyped total look consistent, which would hide the real errors your clerks need to see.
2. **Option 1 plus a check that VAT equals lines × a stated rate** (e.g. 20%, 21%, 0%). This closes the invented-VAT gap, but code now needs a closed list of rates, which is a new constrained decision and must be agreed.
3. **Code-only rate list**, checking `total == lines_total × (1 + rate)` for a fixed set of rates without a VAT field. Simplest, but it accepts any total that happens to match a rate and doesn't use the invoice's own VAT figure.

I'd recommend option 2: it keeps the Brightwell invoice going through and still sends a mistyped total or wrong quantity to a clerk.

Once you pick an option (and confirm the rate list, if you want one), I'll make the code change, update the charter's `status` and prompt lines with your reason, add tests for the Brightwell case and for a mistyped total, and run the free checks. Any eval or model call would come after I agree a spending budget with you.