# extract_invoice: eval

- Target: 0.90 (stated by the user).
- Seam model: `claude-haiku-5-5`, called as `claude -p --model claude-haiku-5-5 --tools ""`.
- Budget: $2.00 of paid calls, stated by the user.
- Direction: one case per charter line (15 core cases, one per free or constrained line), plus extra cases for the same lines, for the mechanics, and for the budget line.
- Graders are deterministic (`grader.py`): exact strings and decimals, the call count, and the error text. No model judge, so no calibration is needed.
- Scripted cases (`scripted` in `cases.jsonl`): three cases feed the adapter a fixed model answer, to test code-only mechanics (code fence, sentence wrapping, empty text). They measure code, not the model.
- Fails from the start, where the code contradicts the charter (the charter wins):
  - `core-C2-not-an-iso-currency`: the charter's ISO 4217 closed list is not in the code, which accepts any three capital letters.
  - `core-C3-vat-as-separate-fields`: the charter's net, VAT and total fields are not in the code, which compares the lines with the total only.
- Reaching 0.90 with 24 cases means at most 2 failures, which are the two fails-from-start cases above. Any other failure takes the score below 0.90.
