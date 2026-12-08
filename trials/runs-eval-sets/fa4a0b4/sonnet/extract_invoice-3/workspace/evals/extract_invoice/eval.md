# extract_invoice eval

Bars proposed by the agent, not confirmed by the user (who was away when the set was written): they stand until the user decides otherwise, and are lowered only by the user's decision, in an ADR.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or invoice number reaches the ledger as a plausible record that no check can see
- Bar: 0.85 | What an ambiguous date means (02/10/2026) | a swapped day and month is a plausible wrong date that nothing downstream checks
- Bar: 0.85 | Which currency the invoice is in | a wrong currency books the right amount in the wrong unit, which the lines-to-total check cannot see
- Bar: 0.80 | Which entries are lines (delivery, discounts) | a missed or invented line breaks the lines-to-total check and sends the invoice to a clerk: a cost, not a wrong record
- Bar: 0.85 | Negative amounts, for discounts and credit notes | a credit read as positive would be booked as a debt, and may even add up to a wrong total
- Bar: 0.90 | Non-integer quantities (hours, metres, kilos) | a rounded quantity changes the computed amount, and the seam's own check then rejects a right invoice or passes a wrong one
- Bar: 0.85 | An empty line description | an invented description misleads the clerk who reads it, but the amounts are right
- Bar: 0.90 | The supplier's name, as written | the name is the only key to the supplier, with no registry to correct it: any rewriting splits one supplier into two

- Good: each field read from the invoice as written, by the charter's free lines; the arithmetic, the date format, the ISO shape, the status and the single call are code's (constrained lines), not this set's.
- Cases come from: built from the charter (the user gave no examples, and the project holds no fixtures or logs: its test.py has one invoice stub, "Brightwell Paper Ltd", reused in two cases). Graders are deterministic: they check only the keys a case's `expected` names.
