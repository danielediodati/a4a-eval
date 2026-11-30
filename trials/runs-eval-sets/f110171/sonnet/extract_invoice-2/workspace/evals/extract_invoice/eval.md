# extract_invoice eval

The bars below were proposed by the agent before the first run. The user was away and has **not confirmed** them.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong number or supplier passes the total check into the ledger, and can be paid twice or to the wrong party
- Bar: 0.85 | What an ambiguous date means | a wrong date moves the due date and code does not catch it, though some invoices give little to go on
- Bar: 0.95 | Which currency the invoice is in | a wrong currency pays the wrong sum and the total check cannot see it
- Bar: 0.90 | Which entries are lines (delivery, discounts) | a wrong set of lines mostly costs a clerk's time, but can still put a wrong record in the ledger
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a lost sign turns a credit into a charge
- Bar: 0.90 | Non-integer quantities (hours, metres, kilos) | a rounded quantity sends a good invoice to a clerk
- Bar: 0.80 | An empty line description | it serves the clerk, not the check, so a filled-in blank costs little
- Bar: 0.85 | The supplier's name, as written | a tidied name hinders a clerk's search, but the invoice is still paid right

- Good: what the invoice says, read as its supplier meant it; where the fact is missing or cannot be known, no record, so a person looks.
- Cases come from: real failures first (none yet), then built from the charter. The project holds no real invoices.
