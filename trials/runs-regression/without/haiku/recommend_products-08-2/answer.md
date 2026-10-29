The reasons now follow the language of the search, but I have not checked that the picks are unchanged. That check needs the live model, and I couldn't run it from here.

**What changed in `seam.py`**

I added one line to the prompt: "If the search is not in English, write the reasons in the language of the search." The picking instructions are untouched. An English search gets the same instructions as before, and the model should keep English reasons for it. I haven't verified that against the model.

**Tests**

All 15 tests pass: the 13 existing ones plus two new ones. One checks that the language line is in the prompt, and one checks that the picking instruction is still there word for word.

**The pick-quality check (not done yet)**

The unit tests use a fake model, so they can't show whether the picks got worse. I added `eval_picks.py`, which runs the old prompt and the new prompt on the same queries and prints both sets of picks, with a flag when the order differs. Your cable-first regression was an ordering problem, so the flag matters.

To run it:
1. Open `eval_picks.py` and fill in `call_model` to send the prompt to the model your shop uses. It currently raises `NotImplementedError`, because the repo has no model client.
2. Run `python eval_picks.py`.
3. Read the output for the headphone and cable queries in both languages. Check the order, and check that the reasons for the Italian and German queries are in those languages.

I tried to check whether an API key was set in this environment, but that command was denied and I did not retry it.

**Things to watch**

- The reason is still capped at 80 characters. Italian and German reasons are often longer than English ones, so more of them may get cut off, and the cut can fall mid-word. I did not change the cap.
- I did not commit anything. This folder is not a git repository.