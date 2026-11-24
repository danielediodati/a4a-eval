Tasks should now come out with their owners when the notes name the person, including by first name, nickname or initial. I haven't confirmed this with the real model yet.

**What was wrong:** The prompt asked for the owner "as written in the list above" and never said that "Tom" means Tom Becker. The model wrote the short name, and the code then dropped it because it isn't on the attendee list.

**What I changed:** In `seam.py`, the owner instruction now tells the model to copy the full name from the attendee list when the notes use a first name, nickname or initial (for example "Tom", "Tommy" or "Ana R."). If the notes don't make clear which attendee it is, the model writes "none". The code check is unchanged: an owner still has to match an attendee exactly, and anything else still becomes `None`.

**Charter:** No charter line moved. The owner choice is still the model's, and the attendee check is still in code, so `evals/action_items/charter.md` is untouched.

**Tests:** I added one test in `test.py` that checks the prompt carries the new instruction. All 18 tests pass. Running your example through the code with a stubbed model gives "Look into the venue" → Tom Becker and "Order the badges" → Priya Raman.

**Not verified:** The tests use a stubbed model, so I haven't checked that the real model follows the new instruction. That needs paid calls, and `evals/action_items/` has no eval set yet. Before I run anything, I'd like you to agree a spending budget for this ticket. A small set of meeting notes like your 3 March example, with first names, nicknames and an ambiguous case, would be enough to check this.