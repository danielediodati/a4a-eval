# extract_invoice eval

Bars proposed before any run of the seam. The user was away and could not confirm them; they are unconfirmed
until the user says otherwise, and none has been lowered since the first run.

- Bar: 0.85 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or invoice number files the invoice under the wrong record, and nothing downstream checks them
- Bar: 0.80 | What an ambiguous date means | a wrong date misfiles the payment term, but a few invoices are ambiguous even to a clerk
- Bar: 0.85 | Which currency the invoice is in | a wrong currency books the amount at the wrong value, and nothing downstream checks it
- Bar: 0.85 | Which entries are lines | a wrong set of lines turns into a `mismatch` and a clerk: costly in time, never a wrong ledger entry
- Bar: 0.85 | Negative amounts, for discounts and credit notes | a missed sign turns into a `mismatch` and a clerk; a credit note booked as a charge would be worse
- Bar: 0.90 | Non-integer quantities | rounding a quantity changes the amount, and the invoice turns into a `mismatch`; the task is plain reading
- Bar: 0.85 | An empty line description | a dropped or invented line costs the clerk time; the description serves the clerk, not the check
- Bar: 0.85 | The supplier's name, as written | a changed name breaks matching against the supplier's other records, and no registry corrects it

- Good: each free decision reads what the invoice says, in the supplier's own terms, with no default imposed on it: the
  supplier is the party that issues the invoice, the name is kept character for character, an ambiguous date is read with
  the supplier's country and language, the currency is inferred when unstated, every charged entry (delivery, fees,
  discounts, credit lines) is a line and no subtotal or note is, signs and fractions are kept, a blank description is
  left blank.
- Cases come from: the charter's free lines, built blind (no example or fixture was given and the project holds none),
  written before any run of the seam. Invoices are VAT-free where the case checks `status`, because the code does not
  yet report VAT apart from the lines (a constrained line of the charter, held by the project's tests).
- Grading: deterministic only (structural and execution checks of `grader.py` on the seam's checked record); no model
  judge, so none to calibrate.
