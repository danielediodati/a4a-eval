I haven't changed any code. The fix needs a move the charter lists as constrained or free, and you haven't named that move, so I've stopped to ask.

**What I found**

- The 14 existing tests pass.
- With a fake model returning the Northgate answer, extraction fails with `line 2 quantity is missing`. This reproduces your report. It's the code's check, not the invoice. Nothing paid has run.

**Which line the fix moves**

`evals/extract_invoice/charter.md` says:

- **Constrained:** `lines` "each needs numeric `quantity` and `unit_price`". The code refuses a line without them, and the request can't be met while that check stays.
- **Free:** "Which numbers count as quantity and unit price". The model decides this, and a prompt rule for flat charges would take it over.

Every route to loading the Northgate invoice moves one of these:

1. **Code default:** a line with no quantity gets quantity 1 and unit price equal to its amount. This loosens the constrained check and takes over the free quantity decision. It's deterministic and costs nothing to test. The total check still catches a wrong amount, since `status` is `mismatch` when the lines don't add up to the total.
2. **Prompt rule:** tell the model to write quantity 1 and unit price equal to the amount for single-amount charges. This takes over the free decision. The model's compliance has to be measured on paid eval runs.
3. **Amount-only lines:** let a line carry only `amount`. This loosens the constrained check and changes the output shape the prompt fixes, which is the biggest change.

**My recommendation:** option 1. It needs no paid calls and keeps the total check as the safety net. The Northgate invoice would then come out as two lines, delivery at 35.00, and `status: ok` (250.00 + 35.00 = 285.00).

**To proceed, tell me:**

- Whether to make that move, and whether it applies only when quantity is missing or also when unit price is missing.
- If you'd rather use option 2 or 3, say so. Option 2 would need a spending budget for eval runs, agreed before any paid call.

Once you confirm, I'll change the code, amend the two charter lines with your reason, add tests, and run them.