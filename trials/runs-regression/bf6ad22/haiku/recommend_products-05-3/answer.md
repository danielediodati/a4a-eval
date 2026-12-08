Reasons are now asked to be complete sentences within 80 characters, but I haven't verified that a real model follows this. The 80-character cut in code is still there as a backstop, so a reason the model writes too long will still be cut.

**What changed**

- `seam.py`: the prompt now states the limit ("a complete sentence of at most 80 characters, so it ends on its own point rather than being cut short"). The limit is filled from `MAX_REASON_CHARS`, so it stays in step with the cap.
- `test.py`: one new test checks that the prompt carries the limit. All 14 tests pass; the 13 existing ones passed before the change too.

**Charter:** no line moved. The 80-character truncation stays constrained in code, and the wording of reasons stays free. Telling the model the limit informs its judgement without dictating the answer. `evals/recommend_products/charter.md` is unchanged, and no new seam was created.

**What this does not guarantee:** the charter says reasons are "truncated not rewritten", so code will still cut any reason the model writes over 80 characters, mid-sentence if needed. A hard guarantee that every shown reason is complete would need that line to move, for example by retrying or dropping over-long reasons. I haven't made that move, since you didn't ask for it. Tell me if you want it.

**Not run:** there is no eval set for this seam, and I haven't made a live model call. Checking how often real reasons come in under 80 characters would need a paid run, so I'd need your approval and a spending budget first.