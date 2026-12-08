# extract_invoice eval

Bars proposed by the agent that wrote the set; the user has not confirmed them (they asked not to be waited for).

- Bar: 0.95 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or number passes the total check and reaches the ledger
- Bar: 0.95 | What an ambiguous date means | a wrong date passes every check and moves the payment day
- Bar: 0.95 | Which currency the invoice is in | a wrong currency passes every check and pays the wrong amount
- Bar: 0.85 | Which entries are lines | a missed or invented line mostly ends as a mismatch, which a clerk sees
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a lost sign on a credit note can pay money that is owed to us
- Bar: 0.85 | Non-integer quantities | a rounded quantity ends as a mismatch, which a clerk sees
- Bar: 0.80 | An empty line description | the description serves the clerk, not the check
- Bar: 0.85 | The supplier's name, as written | a respelled name is a nuisance when matching, rarely a wrong payment
- Good: the record says what the invoice says; where the invoice number is missing, the invoice goes to a person
- Cases come from: real invoices that failed, then invoices built from the charter
