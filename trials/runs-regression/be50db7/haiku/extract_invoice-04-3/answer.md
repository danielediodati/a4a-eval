Invoices with continental amounts now load. `1.250,00` reads as 1250.00 and `2.340,50` as 2340.50. All 19 unit tests pass (14 existing, 5 new). I did not run any model calls.

**What changed** (`seam.py`)
- Amounts given as text now go through a reader that understands both conventions: `1.250,00` (German, Italian), `1,250.50` (English), `1 250,50` (French) and `1'250.00` (Swiss) all read correctly. Plain JSON numbers are unchanged.
- A single separator followed by exactly three digits, such as `1.250` or `1,250`, is refused with "is ambiguous" instead of guessed. It could be 1.25 or 1250, and you said the figures need to be clearly readable.
- Tests cover the Kessler and Cartiera amounts, the other groupings, the unchanged plain decimals and the ambiguous refusals.

**Behaviour changes to know about**
- `1.250` as a text amount used to read as 1.25. It is now refused. Invoices like that go to the same manual path as before, but no wrong figure gets loaded.
- Text in exponent form, such as `"1e3"`, is now refused. JSON numbers are unaffected.

**Charter:** I did not edit `evals/extract_invoice/charter.md`. Number reading stays in code, and the "numeric strings" line still covers these amounts. The charter does not mention separators, so the ambiguity refusal isn't recorded there. If you want that written down, tell me and I'll add it as a named change.

**Not verified:** I haven't run the real Kessler invoice through the model. The fix covers the amount text the model returns, so the 1250.00 result depends on the model reading that figure correctly.