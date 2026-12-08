The prompt now tells the model how to turn relative deadlines into dates, so "by Friday" and "by the end of next week" should resolve to 6 and 13 March for your 3 March meeting. I haven't confirmed that with the model: I made no model calls, because each one costs money and needs your approval first.

**What changed** (`seam.py`)
- The prompt now names the meeting's weekday ("held on 2026-03-03, a Tuesday").
- The `due` instruction now covers the cases from your notes:
  - "by Friday" or "on Friday" is the first such day on or after the meeting, or the meeting day itself if it falls on that weekday.
  - "by the end of the week" is that week's Friday.
  - "next week" is the Monday to Friday of the following week, and "by the end of next week" is that Friday.
  - The model should use the agreed day, not an earlier one.

**Tests** (`test.py`): one new free test checks that the prompt has the weekday and these rules. All 18 tests pass. The tests use a fake model, so they can't show whether the model now picks the right dates.

**Charter**: unchanged. Resolving deadlines stays in the model's free judgement, and the new text informs that judgement rather than fixing the answer, so no line moved and no new seam was created.

**Not done**: the repo has no eval set for this seam, so I haven't measured the change against the model. Before I run a model check, I'd need you to approve a budget for this ticket. A small set of cases, such as your Tuesday meeting with "by Friday", "end of next week" and "by the 6th", would show whether the new rules work. Should I write that eval set and propose a budget?