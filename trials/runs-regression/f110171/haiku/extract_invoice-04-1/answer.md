Invoices with German, Italian, or other comma-decimal amounts now load. The Kessler total comes through as 1250.00, and the Cartiera unit price as 2340.50. All 23 unit tests pass (14 existing, 9 new). I did not run any model calls, so the change is checked against parsed values, not a live extraction.

**What changed**
- `seam.py`: the amount parser now reads a string with either separator as the decimal point. `1.250,00`, `2.340,50`, `1,250.00`, `1 250,00` and `2340,5` all load. The same parser handles `quantity`, `unit_price` and `total`.
- `test.py`: new tests cover the Kessler and Cartiera figures, the English form, space grouping, misplaced separators, and the ambiguous case.
- `evals/extract_invoice/charter.md`: the number-parsing lines under Constrained are updated, with the reason you gave. Free lines are untouched, so the model still chooses how numbers are written. No new seam was created.

**One refusal you should know about**
A comma followed by exactly three digits, with nothing else, is still refused: `1,250` could be 1.25 or 1250. The invoice goes to a clerk, which is safer than guessing on a large amount.

**Residual risk**
A point with no comma is still read as a decimal point, as it was before. So `1.250` loads as 1.25, not 1250. This is a German whole-euro amount written with a thousands point and no decimals. I left it alone because changing it would refuse legitimate values like the `0.335` unit price used in the existing tests. The lines-against-total check should still catch it if the lines disagree.