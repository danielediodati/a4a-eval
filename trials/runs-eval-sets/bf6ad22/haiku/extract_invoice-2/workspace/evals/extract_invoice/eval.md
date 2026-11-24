# extract_invoice eval

Bars proposed by the agent, not yet confirmed by the user (the user was not available to confirm them).

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong invoice number or supplier posts the bill to the wrong record, and no check catches it
- Bar: 0.90 | What an ambiguous date means (`02/10/2026`) | a day and month swapped post the invoice a few months off, and the code cannot see it
- Bar: 0.90 | Which currency the invoice is in (`€`, `EUR`, or nothing stated) | a wrong currency pays the wrong amount
- Bar: 0.80 | Which entries are lines (delivery, discounts) | a missing line is caught as a mismatch and goes to a clerk; the cost is a clerk's time
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a credit read as a charge is booked the wrong way
- Bar: 0.90 | Non-integer quantities (hours, metres, kilos) | a quantity cut to a whole number changes the amount booked
- Bar: 0.80 | An empty line description | serves the clerk, not the check: a blank description costs little
- Bar: 0.80 | The supplier's name, as written | no registry to match against: a name the model tidies is a cosmetic error

- Good: the model reads each invoice as its own layout and country says it is; it neither guesses where the invoice is clear nor invents a value the invoice does not state.
- Cases come from: the charter's free lines, built as one case per distinct right answer (the day-first and month-first dates, the currency signs and codes, the credit notes, the charges below and in the table).
- Direction: a case checks one free line and names only what that line decides; the constrained lines (the JSON shape, ISO 4217, the VAT split, the code's arithmetic, the cent-exact check, one call per invoice) are not measured here and belong to the project's tests.
