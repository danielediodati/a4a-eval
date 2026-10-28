I've changed the prompt so the reason is written in the language of the search, but I haven't measured whether the picks got worse. Nothing is live-ready until that's done.

**What changed**
- **Prompt:** in `seam.py` the instruction now ends "…one short reason, addressed to the customer, written in the language of the search". The picking instruction and the catalogue listing are untouched.
- **Language detection:** the model works out the language from the query. Code has no language list or detection, and an English search should come out as before.
- **Test:** I added one test that checks the instruction is in the prompt. All 14 unit tests pass. They only check what's sent to the model, not what it answers.

**Charter lines I amended, because you asked for this change**
- **Free, the reason's wording and language:** it now says the prompt asks for the language of the search, and the model recognises that language itself.
- **Constrained, "prompt shape is fixed":** it now records the new wording in the instruction.

I changed nothing else in the charter. Both amendments cite your request as the reason.

**Why I haven't shown the picks are no worse**
- **No eval set:** the project has no cases, grader, target or eval runner. I haven't written one, because nobody asked for one and the target has to come from you.
- **Paid calls:** a real check calls the model, and I'll make no paid call before we agree a spending budget.
- **Cables-first risk:** changing the prompt can shift the picks, as it did last time. The check needs headphone searches in English, Italian and German, with the expected picks. Cables ranking above headphones should count as a failure.

**What I need from you**
1. Do you want me to build that eval set? I'd cover English searches, to confirm they stay the same, plus Italian and German ones like your two examples.
2. What score counts as "not worse"? For example, the pick-quality score of the old prompt on the same cases.
3. What is the spending budget for this ticket, in dollars?

I'd also check one more thing: German and Italian reasons run longer, and the 80-character cut is hard. Some of them may be cut off mid-word.