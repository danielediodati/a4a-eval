Tickets that the model did not really judge now carry a `judged: False` flag, so the ticket list can show them for a person to look at straight away.

**What changed**
- `seam.py`: every result now includes `judged`. It is `True` only when the model returned a usable queue and a usable urgency. If either one was missing or outside the allowed list, the fallback applies (`general`/`normal`) and `judged` is `False`. A real `general`/`normal` answer from the model gives `judged: True`, so it is still distinguishable from a fallback.
- `test.py`: two existing assertions now include the new key, and I added three cases: a real general/normal verdict, one unusable field, and a missing urgency line. All 14 tests pass (11 before).
- `README.md`: documents `judged`.

**What did not change**
- No model call was added, so nothing was spent. No new seam was created, so there is no new charter.
- No decision moved. The fallbacks, the enterprise bump and the closed lists are the same code as before.
- I did not edit `evals/triage_ticket/charter.md`. Its Output line still lists only the four original fields, so it is now out of date. Under AGENTS.md I can only change a charter line for a move you name. If you want the line updated, say so and I'll add it.

**What you still need to do**
- The ticket list is not in this repo. It needs to read `judged` and show `False` tickets at the top, or with a marker. I can't make that change from here.
- `judged: True` means the model gave a verdict, not that the verdict was right. A model could still send the warehouse ticket to `general` with a confident answer. This flag catches the tickets that got no verdict at all; it won't catch a wrong one.
- If the model call raises an error, the function propagates the exception and produces no row. Whatever calls `triage_ticket` has to decide how to handle that. I did not change it.