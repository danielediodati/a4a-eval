# extract_invoice eval

Bars were proposed by the agent before the first run; the user was away and has not confirmed them.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong invoice number reaches the ledger as `ok`: no check catches it
- Bar: 0.90 | What an ambiguous date means (`02/10/2026`) | a wrong issue date reaches the ledger as `ok`: no check catches it
- Bar: 0.90 | Which currency the invoice is in (`€`, `EUR`, or nothing stated) | a wrong currency reaches the ledger as `ok`: no check catches it
- Bar: 0.80 | Which entries are lines (delivery, discounts) | a missed or extra line breaks the sum, so the invoice goes to a clerk as `mismatch`
- Bar: 0.80 | Negative amounts, for discounts and credit notes | a wrong sign breaks the sum, so the invoice goes to a clerk as `mismatch`
- Bar: 0.80 | Non-integer quantities (hours, metres, kilos) | a rounded quantity usually breaks the sum, so a clerk sees it
- Bar: 0.80 | An empty line description | an invented description serves the clerk less, but harms nothing in the ledger
- Bar: 0.90 | The supplier's name, as written | a rewritten supplier name reaches the ledger as `ok`: no check catches it, and the ledger keys on it
- Good: the record holds what the invoice says, read as its supplier's country and language write it; each case checks one decision and leaves the rest to the model.
- Cases come from: built from the charter (the project holds no traces and the user gave no examples); the supplier name of `test.py`'s fixture is reused in one case.
