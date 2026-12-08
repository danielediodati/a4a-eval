# extract_invoice eval

Bars are proposed by the agent and are not yet confirmed by the user: they were set before the first run, and the user has not seen them.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description: reading invoices laid out by every supplier differently is why the model is here. | a wrong supplier or invoice number is a wrong ledger record, with no sign that it is wrong
- Bar: 0.90 | What an ambiguous date means (`02/10/2026`): the model sees the supplier's country and language; a fixed day-month rule would be wrong for half of them. | a day and month swapped is a wrong due date, paid on the wrong day
- Bar: 0.90 | Which currency the invoice is in (`€`, `EUR`, or nothing stated): inferring it is reading. | a wrong currency books the amount in the wrong money
- Bar: 0.80 | Which entries are lines (delivery, discounts): the layout differs per supplier. | a missed delivery line is a mismatch that goes to a clerk, not a wrong record
- Bar: 0.90 | Negative amounts, for discounts and credit notes: they are real invoice content. | a dropped discount or credit note makes the ledger pay more than is due
- Bar: 0.90 | Non-integer quantities (hours, metres, kilos): a whole-number rule would be no real constraint. | a rounded quantity is a wrong line amount
- Bar: 0.80 | An empty line description: it serves the clerk, not the check. | a blank row dropped from the lines makes the invoice a mismatch that goes to a clerk
- Bar: 0.80 | The supplier's name, as written: there is no supplier registry to match against; with one, membership would be a constraint. | a shortened name is not found by the clerk who looks for it, but the record is still right

- Good: the record matches the invoice on every field the case names; a clear answer where the invoice is clear.
- Cases come from: the charter's free lines, built from the charter; no real invoices from the project yet (the project holds none).
