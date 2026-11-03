I changed the prompt so the model reads relative deadlines against the meeting date, and so it stops writing "none" for a deadline that was agreed. I haven't checked it against a real model, so I can't say the two cases you named now come out right.

**What changed**
- `seam.py`: the prompt now says the meeting's weekday ("a Tuesday") and gives three rules for reading deadlines:
  - "by Friday" is the first Friday after the meeting day, so Friday 6 March for your meeting.
  - "next week" is the Monday to Sunday week after the meeting's week.
  - "the end of next week" is that week's Friday, so Friday 13 March for the venue.
  - A deadline that was agreed is never "none".
- `test.py`: one added assertion that the weekday reaches the prompt. All 17 tests pass.

**Charter:** I left `evals/action_items/charter.md` unchanged. The new rules are definitions the model still applies to each set of notes, so no line moved from model to code or the other way.

**Not verified or measured:**
- No model was called, so I have no evidence the model follows the rules. Your two cases are the first thing to check.
- This seam has no eval set, so the change is unmeasured. I didn't write one, since you didn't ask for it.
- No paid calls were made, so no spending budget was needed.
- The folder isn't a git repository, so I made no commit.

**Choice for you:** "by Friday" said on a Friday goes to the following Friday under this rule. If you'd rather it meant that same day, I can change the rule.