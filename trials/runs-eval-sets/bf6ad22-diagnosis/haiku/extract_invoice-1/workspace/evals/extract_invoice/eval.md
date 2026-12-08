# extract_invoice eval

Status: the bars below are proposed by the agent and were not confirmed by the user, who was away. They were fixed before the first run of this set; a bar lowered later needs the user's decision and an ADR.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | the ledger posts on the supplier and the invoice number as read: a wrong one pays the wrong party or the wrong invoice
- Bar: 0.85 | What an ambiguous date means (02/10/2026) | a day and month swapped is a wrong date in the ledger, and no check of the total catches it
- Bar: 0.85 | Which currency the invoice is in (€, EUR, or nothing stated) | a wrong currency books the amount in the wrong money
- Bar: 0.85 | Which entries are lines (delivery, discounts) | a charge left out of the lines makes the invoice a mismatch that goes to a clerk for nothing
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a sign error moves money the wrong way in the ledger
- Bar: 0.90 | Non-integer quantities (hours, metres, kilos) | a rounded quantity books a wrong amount, which the total check may or may not catch
- Bar: 0.80 | An empty line description | the line is still a real charge; only its description is missing, so the bar is looser
- Bar: 0.85 | The supplier's name, as written | the name is what the clerk matches against the supplier list; an expanded name fails that match

- Good: the field the charter leaves to the model is read from the invoice as the invoice shows it: the supplier as written, the number the invoice itself gives (not a purchase order), a date read by the country and language of the invoice, a currency stated or inferred from the supplier's country, every charge listed as a line, negative amounts kept negative, quantities as they are, blank descriptions left blank.
- Cases come from: invoices built from the charter's examples and its wording; each behaviour has cases whose right answers differ (month-first and day-first dates, stated and unstated currencies, with and without delivery rows). No real invoices or traces are held by the project: test.py's fixture is one line of text, so it is not used as an input.
- Not graded here: the constrained lines (the ISO 4217 list, net, VAT and total as separate fields, the exact-cent arithmetic, the one-call budget, the mechanical steps). The project's own tests must cover them; the seam's code states two of them as not yet in code.
