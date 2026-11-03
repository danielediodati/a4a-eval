Invoices with German- or Italian-style amounts now load with the right figures. `1.250,00` reads as 1250.00, and `2.340,50` reads as 2340.50. The 18 unit tests pass, including new ones for both invoices in your report. I did not run the real Kessler invoice, since I don't have its text or lines. The new tests use lines that sum to 1250, and the test for the Kessler total passes.

**What changed**

- **`seam.py`**: amounts are read in the plain form first, as before. Failing that, the last `.` or `,` followed by one or two digits is the decimal point. Other separators (`.`, `,`, space, apostrophe) group thousands in threes. So `1.250,00`, `1,250.00`, `1 250,00`, `1'250.00` and `1.250.000,00` all read correctly.
- **Refused as ambiguous**: `1,250` (could be 1.25 or 1250), `1,250,00`, and `12.34.567`. These raise the same "is not a number" error as before, so a clerk still sees them. I chose refusal over guessing, since a wrong amount is the costly failure.
- **`test.py`**: four new tests, covering the Kessler total, an Italian unit price, the grouping conventions, and the refused forms.
- **`evals/extract_invoice/charter.md`**: this is the move you asked for, so I amended the `lines` and `total` constrained lines. The reason recorded is that German and Italian suppliers' amounts were being refused outright. The prompt is unchanged, and the model still decides which figure is the total.

No model call was made, so nothing was spent. No new seam was created, so no new charter was needed.

**One gap to decide on**

A bare dot with three digits, like `1.250`, still reads as 1.25. That is the existing plain-decimal behaviour, and I kept it so dot-decimal answers from the model don't change. An Italian invoice that writes an amount with a dot and no cents could therefore load wrongly. The mismatch check catches it when the lines disagree with the total. It would not catch the case where both the lines and the total are written the same way. Should I treat `1.250` as ambiguous too and refuse it? That would also refuse some answers that load today, so it's your call.

**Not handled**

Amounts with a currency mark attached, such as `€1.250,00` or `EUR 1.250,00`, are still refused. I left that alone because it was not in your report.