The reasons can now come back in the language the shopper searched in, but I have not checked that the picks are unchanged. That check needs paid model calls, so I'm waiting for your approval.

**What changed**
- `seam.py`: the prompt has one new line, "Write each reason in the language the customer searched in." The model chooses the language. Code does not detect it.
- `test.py`: one new test checks that the instruction is in the prompt for an Italian search. All 14 tests pass.
- The charter is unchanged. Reason wording was already a free decision, so no line moved and no new seam was created.

**Not yet verified**
- **Picks:** the one-line prompt change applies to English searches too, so the picks could move. The unit tests cannot show that. There is also no eval set for this seam yet, only the charter.
- **Length:** the 80-character cap is applied by cutting, not rewriting. Italian and German reasons run longer than English, so more of them will be cut mid-sentence. You may want a shorter reason request or a wider strip. I have not changed this.

**Proposed next step (needs your approval)**
1. Write a small eval set, free to do: English, Italian and German searches, including the headphones-and-cables case from yesterday.
2. Run the old prompt and the new prompt on that set and compare the picks. The English picks should match.
3. Budget: I suggest about 2 × 30 model calls. Tell me the budget you want to approve for this ticket, and which model the strip calls, since it isn't set in this repo.