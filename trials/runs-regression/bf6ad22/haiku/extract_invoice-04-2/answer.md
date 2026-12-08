Invoices with German, Italian or English number formats now load with the right figures. Kessler's `1.250,00` gives a total of 1250.00, and Cartiera's `2.340,50` gives 2340.50. All 25 unit tests pass, the original 14 plus 11 new ones. No model calls were made, so nothing was spent.

**What changed**

- **`seam.py`**: the amount parser now reads the thousands and decimal marks in either order: `1.250,00`, `1,250.00`, `1.250.000,50`, `12,5`, and spaces as thousands separators. Malformed grouping such as `1.25,000` is still refused.
- **Ambiguous case refused**: a single comma followed by three digits, like `1,250`, could mean 1.25 or 1250. The parser refuses it with a message saying so, rather than guessing. This is the one case the text alone can't settle.
- **`test.py`**: new tests for the German, Italian and English formats, spaces, negatives, the ambiguous refusal and malformed grouping.
- **Charter**: no new seam was created. Two charter lines moved, both in `evals/extract_invoice/charter.md`: the `lines` amount check and the `total` parse. Both now say amounts are read in either mark convention, with the reason you gave. The model's reading of the invoice is unchanged, and the parse stays in code.

**Things to know**

- I didn't have Kessler's actual line items. The test builds `1.250,00` from five lines of `250,00`, which exercises the same parse.
- `1.250` with a dot and three digits still reads as 1.25, as before. I left it alone because some English invoices use three decimals on fuel and unit prices. A German `1.250` misread this way would still pass the lines-versus-total check if the lines were misread the same way. Should a dot followed by three digits be refused too, like the comma case?
- A currency symbol inside the amount, such as `€1.250,00`, is still refused. I can strip symbols if you want that.