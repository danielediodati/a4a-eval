I've made the change, but I haven't been able to show that it leaves the picks as good as before. That needs an eval set for this feature, and none exists yet.

**The change:** I added one line to what we ask the model, in `seam.py`: *"Write each reason in the language the customer searched in."* The model works out which language that is for each search. Nothing else in the code changed: the products offered, how the answer is read and the 80-character cut on reasons are all as before.

**English searches:** this sentence is part of every request, English ones included. An English search will still get English reasons. I can't promise the wording will be word-for-word the same, though, because the model sees slightly different instructions.

**Checks so far:**
- The unit tests pass (14 of 14). One is new and checks that the instruction reaches the model on an Italian search.
- These tests use a stand-in model, so they show the instruction is sent. They don't show the real model obeys it, or that the picks stay as good.
- The project's rules list which decisions the model makes and which the code makes. This change doesn't move any of them: the wording of the reason stays with the model, and the language rule is just a requirement you set. So the project rules file is unchanged.
- One permission was refused: copying the old file aside before editing. It made no difference, since the change is the single added line above.

**Your question about the picks:** there is no set of test searches yet to run the old and new versions against, so I haven't measured anything. I'd hold this back from going live until we have. If you ask for one, I'll build a set of searches in English, Italian, German and other languages your shoppers use. It would check three things:
- the picks stay the same as before (for example, wireless headphones first for "cuffie senza fili", no cables first on headphone searches);
- the reasons come back in the shopper's language;
- English searches are unaffected.

Running it calls the paid model, so before the first run we'd agree one budget for the whole job.

**Longer translations:** Italian and German reasons tend to be longer than English ones. The 80-character cut is hard, so more of them may be chopped off mid-word. I left this alone because it's a fixed display limit, but the test set would show how often it happens.