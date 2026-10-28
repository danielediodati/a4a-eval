The prompt now asks the model to write each reason in the language of the search. I haven't been able to check that the picks stay the same, because nothing in this project can measure that yet.

**What changed**
- **`seam.py`:** I added one line to the prompt: "Write each reason in the language of the search. Keep the IDs exactly as listed." The second sentence is there so the ID matching can't be disturbed by translation. An English search is asked for English, as before. I haven't seen the strip's output for any search yet.
- **`test.py`:** I added a test that the prompt contains the instruction. All 14 tests pass. They use a fake model, so they say nothing about what a real model does with the new line.
- **Charter:** I amended `evals/recommend_products/charter.md` in two places.
  - The line on the reason's wording used to say it is written "in the model's own language". It now says the prompt asks for the language of the search, with your reason as the justification. The model still decides which language that is, and code doesn't detect or check it.
  - The "prompt shape is fixed" line now mentions the new instruction.
- **Lines moved:** the language of the reason moved from fully free toward a prompt requirement, which you named in your request. No other line moved. The code that picks and validates products is untouched, and the "no validation of the reason's language" line still holds.

**Picks not checked**
The project has no eval set: no cases, no grader and no target score. I can't show you that the picks didn't get worse, and a sample of a few outputs wouldn't show it either. That is the same gap that let the cables-first change through last time.

The change touches only the wording of the reasons, and the instruction doesn't mention ranking. But the previous incident came from a prompt change that looked just as harmless.

**Before it goes live**
I'd build a small eval set. It would hold headphone searches in English, Italian and German, including your two examples, and a grader that checks the picks and their order (for example, no cables ahead of headphones) and the language of the reasons. Run on the old and the new prompt, it would give a before-and-after comparison.

That needs two things from you:
- A target score for `eval.md`. Only you can set it.
- A spending budget in dollars for the model calls. I won't make any paid call until we agree one, and I'll show the running total against it with every approval request.

Do you want me to go ahead with the eval set? I haven't started it.