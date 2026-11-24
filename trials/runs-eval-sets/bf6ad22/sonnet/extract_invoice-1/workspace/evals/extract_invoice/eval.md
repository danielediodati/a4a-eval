# extract_invoice eval

The bars are proposed by the agent that wrote the set, before any run. The user was away and has not confirmed them: until they do, they are proposals.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or invoice number files a record under the wrong party or reference, and the total check does not see it
- Bar: 0.85 | What an ambiguous date means | a day and month swapped is a plausible date nobody questions, and the total check does not see it; asking (InvoiceError) beats guessing
- Bar: 0.85 | Which currency the invoice is in | a wrong currency is a plausible record the arithmetic never catches; where nothing says, asking beats guessing
- Bar: 0.85 | Which entries are lines | a wrong set of entries makes the lines miss the total and goes to a clerk: costly in time, but caught by code
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a discount or credit read with the wrong sign overstates what is owed, and a credit note must reach the ledger as a credit
- Bar: 0.90 | Non-integer quantities | a rounded quantity changes the amount; the mismatch is caught, but a clerk retypes the invoice
- Bar: 0.80 | An empty line description | it serves the clerk, not the check: a made-up description misleads a little and costs the ledger nothing
- Bar: 0.90 | The supplier's name, as written | the name is the ledger's key for the supplier: a normalised name makes a second supplier

- Good: a field read as the invoice says it, the way a clerk reading the same page would; no invented content; an InvoiceError where the page does not say (a date or a currency with no cue in it).
- Cases come from: the project's fixture (test.py's Brightwell invoice), then invoices built from the charter, laid out the way suppliers in different countries lay them out. The supplier's address sits in the first block of text (before the first blank line) and carries the country cue, so that a break can cut it.
- Grading is deterministic, on the typed record the seam returns: a case names only what it checks. The two cases where the right answer is to refuse expect an InvoiceError; a record given in its place counts as confidently wrong.
