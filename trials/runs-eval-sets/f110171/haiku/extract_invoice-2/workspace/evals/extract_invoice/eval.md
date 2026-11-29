# extract_invoice eval

Proposed bars, written before the first run; not yet confirmed by the user.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description: reading invoices laid out by every supplier differently is why the model is here. | a wrong supplier or invoice number sends a record to the ledger under the wrong party or reference
- Bar: 0.90 | What an ambiguous date means (`02/10/2026`): the model sees the supplier's country and language; a fixed day-month rule would be wrong for half of them. | a day and month swapped post the invoice on the wrong date
- Bar: 0.90 | Which currency the invoice is in (`€`, `EUR`, or nothing stated): inferring it is reading. | a wrong currency misstates the amount in the ledger
- Bar: 0.90 | Which entries are lines (delivery, discounts): the layout differs per supplier. | a dropped delivery or a counted subtotal makes the lines disagree with the total and sends the invoice to a clerk
- Bar: 0.90 | Negative amounts, for discounts and credit notes: they are real invoice content. | a sign lost turns a credit into a charge
- Bar: 0.90 | Non-integer quantities (hours, metres, kilos): a whole-number rule would be no real constraint. | a rounded quantity corrupts the line amount
- Bar: 0.80 | An empty line description: it serves the clerk, not the check. | a blank description is harmless by the charter; only a dropped line matters
- Bar: 0.90 | The supplier's name, as written: there is no supplier registry to match against; with one, membership would be a constraint. | the clerk checks the name against the paper invoice, so a changed name is an error

- Good: the record matches the invoice as printed: the named parties and numbers as written, the date the country's convention gives, the currency the invoice states or implies, the lines the invoice lists, with signs and fractions kept.
- Cases come from: the charter's free lines, built as invoices from several countries and languages. The project holds no real invoices (test.py has one placeholder text), so every case is built from the charter; no case expects the model to ask, since the output has no channel for a question.
- Not covered here: VAT invoices (the charter's known gap, where the total includes VAT but the lines do not), and the constrained lines (ISO 4217 codes, net/VAT/total split, arithmetic, one call), which are for the project's own tests.
