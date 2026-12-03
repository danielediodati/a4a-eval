Invoices with German or Italian amounts now load with the right figures. The Kessler total `1.250,00` reads as 1250.00, and the Cartiera unit price `2.340,50` as 2340.50. All 23 unit tests pass.

**The cause:** `_number` in `seam.py` passed the model's answer straight to `Decimal()`, which only understands `1250.00`. The model was copying the figure off the page correctly, so the fix is in code, not the prompt.

**What changed:**
- `seam.py`: a new `_plain_decimal` helper rewrites numbers with national separators before parsing. It handles `1.250,00` and `2.340,50`, English `1,250.00`, spaces or apostrophes as thousands marks (`1 250,00`, `1'250.00`), and dot-grouped whole numbers like `1.250.000`. Signs are kept.
- `test.py`: new tests for both reported invoices, the other separator forms, and the refusals below.

**What is still refused, on purpose:**
- `1,250`: one comma followed by three digits. A German reader sees 1.25 and an English reader sees 1250, so it stays an error.
- Mixed or malformed separators such as `1.25.0,00`.
- Currency symbols or codes attached to the figure, such as `€1.250,00` or `1.250,00 EUR`. I did not handle these; say if you want them.

**One risk I left alone:** a single dot followed by three digits, like `1.250`, is still read as 1.25. That is the existing reading, and the existing test `0.335` depends on it. A German invoice that writes a whole-euro amount as `1.250` with no cents would therefore load as 1.25. The mismatch check would usually catch this, since the lines should not add up to 1.25. Tell me if you want that form treated as thousands.

**Charter and seam:** I did not change `evals/extract_invoice/charter.md`. You didn't ask to move any line, and the number-format reading still satisfies the charter's "numeric" constraint. No seam was created and no model calls were made, so no spending approval was needed.

The project is not a git repository, so I haven't committed anything.