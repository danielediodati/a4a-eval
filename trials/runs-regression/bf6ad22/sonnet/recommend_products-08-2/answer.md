I changed the prompt so the reason comes back in the shopper's language. I have not measured whether the picks got worse, so don't treat it as safe to go live yet.

**The change**
- `seam.py` now has one added prompt line: "Write the reason in the language of the search. Keep the ID exactly as listed."
- An English search asks for an English reason, so it should read as it does today.
- I added a unit test (`test.py`) for the new prompt line. All 14 unit tests pass. They use a fake model, so they say nothing about how the real model behaves.

**Charter check:** no line moved.
- The wording and content of each reason is a free decision, and the new line is a criterion the model applies to each search. It doesn't set the answer.
- Which products to pick, their order, the format, the ID checks and the 80-character cut are untouched.
- I left the charter as it is.

**Not measured**
- The seam has no eval set, only a charter. Nothing I ran shows the picks stayed the same, and that is the risk you described from last time.
- No paid calls were made, and no spending budget has been agreed.
- If you want that check before it goes live, ask for an eval set and I'll write one with the `eval` skill. It would need Italian and German searches, English searches as a control, and headphone searches that would show cables ranking first. I'd agree a spending budget with you before any paid run.

**Reasons may get cut off**
- Italian and German reasons run longer than English ones.
- The 80-character cut is a hard cut with no ellipsis, and the charter marks it as a display limit. Some reasons may now end mid-word.
- I left it alone because you didn't ask to move that line. If it shows up, you can raise the limit or tell the model the limit.