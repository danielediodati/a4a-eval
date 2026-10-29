The reason now comes back in the language of the search, but I haven't shown that it leaves the picks unchanged. I have no access to your real model, so that check is still yours to run before this goes live. The unit tests pass (14), but they use a fake model and can't tell you anything about pick quality.

**The change (`seam.py`)**
- I added one line to the prompt: "Write each reason in the language of the search above (for example Italian for an Italian search). Keep the IDs as they are."
- I left the product list, the selection wording and the output format alone. Everything that decides which products are picked is the same as before.
- A new test checks that the prompt carries the instruction and that an Italian reason passes through intact.

**Checking the picks (`compare_picks.py`)**
- The script runs a set of searches through the old prompt and the new one on your real model, then lists every search where the picked IDs or their order differ.
- It includes English, Italian and German headphone and cable searches. It also accepts a file of your own queries.
- Run it as `python compare_picks.py your_module:your_model`. Your module must also define `CATALOG`.
- Model output can vary between runs. Run it once with `--baseline`, which compares the old prompt against itself. Any differences there are normal variation. The new prompt only looks worse if it differs more than that.
- Use a catalogue and queries close to live traffic. The cables-first problem showed up on headphone searches, so include plenty of those.

**Things to know**
- I can't promise that English output is byte-identical to today. The code can't tell which language a search is in, so the instruction goes into every prompt. English searches should behave the same, and the script's English queries are how to confirm that.
- The 80-character cap on reasons still applies. Italian and German tend to run longer than English, so some reasons may be cut off mid-word. Look at a few real outputs, and consider asking the model for a shorter reason or raising the cap.