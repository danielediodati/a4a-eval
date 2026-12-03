The list now keeps the owner's name when the notes say who it is, even if that person wasn't at the meeting. For your 3 March notes, the budget line would come out as **Approve the budget — Marta Olsen — 10 March**. An empty owner now only means nobody took the task, so the tasks you need to chase stand apart from the ones that belong to someone. The 22 unit tests pass, including one built from your Marta Olsen notes. No real model was called, so this hasn't been tried on actual notes yet.

**What changed** (`seam.py`)
- **The model's instructions:** it now names the owner whether or not they were present. People who were there are written as they appear in the attendee list; anyone else is written as the notes name them.
- **The check on its answer:** a name that isn't an attendee is kept only if it appears as whole words in the notes. This still blocks made-up names. A name that is only part of an attendee's name (say "Ana" for Ana Ruiz) is still blanked, because that's a misspelled attendee, not an outsider. If the notes only say "Marta from finance", the owner shows as "Marta".
- **To spot absent owners:** check whether the owner is on the attendee list. If not, that person missed the meeting and should get the list sent to them.

**Rule change:** your request moves one of the rules this extractor was built under: until now, owners had to be people at the meeting. I updated two lines in `evals/action_items/charter.md` and quoted your reason in each:
- "Which attendee owns an item" became "Who owns an item, attendee or not". The model now decides this for people who were absent too.
- "Owner must be an attendee" became "Owner must be an attendee or a person named in the notes". Code still checks the name and blanks it if it can't be found.

I also updated the README's description of the owner field.

**Not measured:** there are no test cases for running this against a real model, so I can't say how often it now gets the right owner. If you want that measured, I can write a set of example meetings to check it against. Running it would cost money, so I'd agree a budget with you first.