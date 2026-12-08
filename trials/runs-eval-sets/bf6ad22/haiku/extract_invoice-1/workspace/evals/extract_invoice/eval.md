# extract_invoice eval

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or invoice number books the invoice against the wrong party or document
- Bar: 0.90 | What an ambiguous date means (`02/10/2026`) | a day and month swapped books the invoice in the wrong period
- Bar: 0.90 | Which currency the invoice is in (`€`, `EUR`, or nothing stated) | a wrong currency misstates every amount on the invoice
- Bar: 0.80 | Which entries are lines (delivery, discounts) | a fee left out sends the invoice to a clerk (lines do not add up): a nuisance, not a wrong record
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a flipped sign books a credit as a debt
- Bar: 0.90 | Non-integer quantities (hours, metres, kilos) | a rounded quantity books a wrong amount in the ledger
- Bar: 0.80 | An empty line description | the description serves the clerk: a blank or invented one is a nuisance, not a harm
- Bar: 0.80 | The supplier's name, as written | there is no supplier registry to match against: a shortened name only misleads the clerk
- Good: the record holds what the invoice says, as written: the supplier and number as printed, dates and currency read from the invoice's own signals (country, symbol, code), each line with its signed quantity, price and amount, and the lines that the invoice's totals add up from.
- Cases come from: built from the charter (no user examples, logs or fixtures exist for this seam yet). Every case is written from the invoice layout and the charter, before any run of the seam.
- Not in this set, named for the project's own tests (constrained lines of the charter): the ISO 4217 list of currency codes, the net/VAT/total arithmetic (not yet in code), the cent-exact sum check, the line amounts computed by code, the one-call budget, the refusal of empty text, the JSON extraction from code fences, and the upper-casing of the currency.
