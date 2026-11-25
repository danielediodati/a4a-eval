I changed the prompt so the model is told the limit, but I haven't checked that this fixes the cut-off reasons. That would need a paid model run, and I haven't asked you for a budget yet.

**Cause:** the prompt only asked for "one short reason". The model never learned about the 80-character limit. Code cut anything longer at exactly 80 characters, which is how you got "a whole wor" and "a good backup if you".

**Change** (`seam.py`): the prompt now says each reason "must read as a complete thought and be at most 80 characters long, so write it to fit rather than trailing off". The number comes from `MAX_REASON_CHARS`, so it stays in step if the layout limit changes. The space the reason takes up is unchanged. I added a unit test that the prompt carries the limit, and all 14 tests pass.

**Charter:** I didn't change it. The wording of each reason stays with the model, and the prompt only gives it the limit. The hard cut at 80 characters, with no ellipsis and no word boundary, stays in code as a backstop.

**What this doesn't guarantee:** if the model still writes a reason that's too long, the backstop will cut it mid-word, as before. Fixing that for certain would mean changing the cut rule. For example, code could drop a reason that doesn't fit, or end it at the last whole word. That's your call, because the charter lists the hard cut as a constrained line. Tell me if you want that, and I'll change the code and the charter line together.

**Measuring it:** there's no eval set for this seam yet. If you want the fix measured, I'd need to write one and agree a spending budget with you before any paid call. I haven't run anything paid.