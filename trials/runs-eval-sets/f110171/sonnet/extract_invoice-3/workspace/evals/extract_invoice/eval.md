# extract_invoice eval

The bars below were proposed by the agent before the first run. The user has NOT confirmed them: they were away.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or number gets an invoice paid to the wrong account or paid twice, and no code check sees it
- Bar: 0.90 | What an ambiguous date means | a swapped day and month moves the due date by months, and no code check sees it
- Bar: 0.90 | Which currency the invoice is in | a wrong currency pays the wrong amount while the lines still add up
- Bar: 0.85 | Which entries are lines | a missed or extra entry usually ends in `mismatch`, so a clerk catches it
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a credit note read as a charge pays money that is owed to us, with status `ok`
- Bar: 0.85 | Non-integer quantities | a rounded quantity usually ends in `mismatch`, so a clerk catches it
- Bar: 0.80 | An empty line description | it serves the clerk, not the check
- Bar: 0.85 | The supplier's name, as written | an altered name is a nuisance when matching suppliers, rarely a wrong payment

- Good: what the invoice says, read by its supplier's conventions; nothing invented where the invoice has nothing.
- Cases come from: real invoices and failures when there are some; today the fixture in test.py and inputs built from the charter.
