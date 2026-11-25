Products with no reason are now dropped from the strip, so every card that appears has a reason under it. The unit tests pass (16, up from 13).

**What changed**
- `seam.py`: a pick whose reason is empty after whitespace is collapsed is skipped. A skipped pick doesn't count toward `limit`, and a later valid line for the same ID can still be used.
- `test.py`: the old test that expected an empty reason now expects the pick to be dropped. I added tests for a blank reason, for a reasonless line followed by a reasoned one for the same ID, and for a dropped pick not using up the limit.
- `evals/recommend_products/charter.md`: one constrained line moved. It used to say a missing reason is "kept with an empty reason" and code "does not reject the pick for lacking prose". It now says the pick is dropped, with your reason recorded there. No other charter line changed.
- `README.md`: the return contract now says each returned product has a reason, and a pick without one is left out.

**What this does and doesn't do**
- For your "wireless headphones" search, the Pico earbuds and the USB-C cable would now be left out. The strip would show only the Aria headphones.
- I couldn't see what the model actually wrote for those two lines, so I haven't established why it left them blank. The change only hides them. It doesn't make the model explain them.
- If you want the earbuds and cable explained, that needs a prompt change, which is a change to the model's behaviour. That would need an eval run, and I'd want a spending budget agreed with you first. I haven't made that change.

No model calls were made, and this isn't a git repository, so nothing was committed. No new seam was created.