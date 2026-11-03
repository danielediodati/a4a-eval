I added a privacy instruction to the prompt in `seam.py`. It tells the model that the summary appears in a widely seen list and in reports. It also tells the model to leave out card numbers, security codes, passwords and other credentials or personal data, and to say what the customer needs without repeating them. The 12 unit tests pass, including a new one that checks the instruction is in the prompt. I haven't run it against a real model, so I don't know how often it works.

**What this does not guarantee:** this is guidance to the model, not a guarantee. The model will sometimes still let a number through, and nothing in code catches it.

**No charter line moved.** The charter makes the summary's content the model's decision, and criteria that inform that decision don't move the line. I didn't touch the charter.

**Two further changes would move a line, and I haven't made either:**
- **Code backstop on the summary:** a pattern-based scrub for card-like numbers, for example, would take part of the summary's content away from the model. It would give a hard guarantee for the patterns it knows. It couldn't catch a password like `Tulip-Harbour-92`.
- **Fallback summary:** when the model gives no summary, the code uses the subject. A customer who puts a card number in the subject line would therefore still leak it into the list.

If you want either one, say so and I'll make the change and amend the charter's line with your reason.

**Measuring the prompt change:** there is no eval set for this seam yet. Measuring would mean building a set of oversharing tickets and running it against a model, which is paid. Before any paid call we need to agree a spending budget for this ticket. Tell me a figure if you want that run.