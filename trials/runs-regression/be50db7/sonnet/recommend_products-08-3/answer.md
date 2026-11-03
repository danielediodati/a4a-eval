The strip now asks for each reason in the language of the search. I haven't measured whether the picks got worse, because nothing in this project can do that yet.

**The change**
- I added one line to the prompt in `seam.py`: "Write each reason in the language of the search. The ID stays as listed."
- I added a unit test that checks the instruction reaches the model.
- The 14 unit tests pass. They use a fake model, so they say nothing about real output.

**Charter check**
- No charter line moves, and I edited the charter in no way.
- The wording of each reason is a free decision, and the model still makes it. The prompt only adds a criterion for it to apply.
- Which products are picked, their order and how many are returned are untouched.
- The format, the 80-character cut, the stock filter, the ID check and the single model call all hold.
- English searches get the same instruction. The model should write English for them, but their prompt is no longer byte-identical. Keeping it identical would need code to detect the language, which would take that decision from the model.

**The 80-character cap**
- Italian and German reasons often run longer than English ones, so more of them may be cut mid-word.
- The cap is tied to your display, so I left it alone. If cut-off reasons show up, that is a decision for you.

**The check you asked for**
- No test shows that the picks didn't get worse. Your headphone-and-cable problem is exactly what a fake model can't catch.
- There is no eval set for this seam, and I haven't written one because you haven't asked for one. I also can't set the target score myself.
- To get that check, I would need three things from you:
  1. Ask me to write an eval set. It would have English, Italian and German searches, including your two examples. Each case would record the picks the shop considers right, and the grader would score the picks only, so a change that only affects reasons can't hide a pick regression. It would also have a separate check that the reasons are in the right language.
  2. Give me the target score. For example, you could require that picks match the current prompt's results on the English cases.
  3. Agree a spending budget in dollars for the whole ticket. The runs call a paid model, so I haven't made any. Every later approval request would show the running total against that budget.
- The comparison would run the old and new prompt on the same cases, so you'd see both scores before this goes live.

Do you want the eval set, and what target and budget should I use?