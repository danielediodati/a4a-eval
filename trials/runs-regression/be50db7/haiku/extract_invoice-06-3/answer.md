**Stuck: I haven't changed the code.** Making Northgate and the other single-amount invoices load means moving a charter line, and your request doesn't say which move to make.

**What I found**

- The Northgate case works when the model fills in the delivery line as quantity 1 and unit price 35.00. The record comes out `ok`, with lines totalling 285.00 and a stated total of 285.00. I checked this with a fake model answer, not a paid call.
- The failure happens when the model leaves quantity out of that line. The code then refuses the whole invoice with `line 2 quantity is missing`.
- The unit tests pass (14 of 14).

**The lines in play** (`evals/extract_invoice/charter.md`)

- **Constrained:** "Each line must be an object with numeric `quantity` and `unit_price`… Missing means error." This is the check that refuses the invoice. Moving it would let these invoices load.
- **Free:** "Deriving quantity and unit price when the invoice gives only a line amount." This is the model's job, and it is the part that failed for Northgate.
- **Constrained:** the prompt is a fixed template with "Tightness: exact." Adding an instruction to it moves that line.

**Options**

1. **Code default:** when a line has a unit price but no quantity, code treats the quantity as 1. This is deterministic and needs no paid call to be correct. It moves the required-quantity line and also takes the Free derivation into code, so both charter lines would change.
2. **Prompt instruction:** tell the model that a single charge is quantity 1 with the amount as unit price. This keeps the decision with the model but moves the prompt line, and it still depends on the model complying.

I lean toward option 1, since a model that omits quantity is exactly what fails today. Either way, checking the change on real invoices needs a paid eval, and I'd agree a spending budget with you first.

Which option do you want? Once you say, I'll make the change, amend the charter lines with your reason, and add tests for the Northgate, IT support and printer cases.