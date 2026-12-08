Owners should now come out as full attendee names when the notes use a first name or nickname. I haven't confirmed this against the model, so it's unverified.

**What changed**
- `seam.py`: the prompt's owner instruction now asks for "the full name of the person responsible, exactly as written in the list above, even when the notes use only a first name, a nickname or an initial". This is a criterion that informs the model's judgement. The fixed template and the owner check are untouched.
- `test.py`: one new test checks that the prompt carries that instruction. All 18 tests pass.

**Which line moved:** none. The charter is unchanged, and no new seam was created.

**Not verified:** I haven't run the model on your notes. Live calls cost money and need your approval, and no spending budget is agreed yet. So I can't say the model will now write "Tom Becker" rather than "Tom". If it still writes "Tom", the owner check drops the name to `None`, as before.

**The stronger fix, which I didn't make:** resolve "Tom" to "Tom Becker" in code when the first name is unique among attendees. That would reliably give the venue to Tom Becker and the badges to Priya Raman. But it loosens the owner check, which the charter lists as constrained. You didn't name that move, so I left it. Should I make it? I'd also amend that line of the charter with your reason. I'd suggest trying the prompt change on a few real meetings first, and adding the code-side match only if the model still misses names.