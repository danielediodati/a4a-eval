I wrote the eval set and ran it on the real seam. It scores 0.56 against your 0.90 target, mostly because 4 of the 16 cases fail by design. The paid calls cost about $0.03 in all, against the $2 you allowed.

The command is on the first line of `evals/action_items/command.txt`:

```
python evals/action_items/run_set.py
```

It calls Haiku 5.5 through `claude -p --model claude-haiku-5-5 --tools ""` and prints the score as its last line. It runs each case once by default; `--k 3` takes a majority of three runs.

## The set

There are 16 cases, all built from the charter plus the README and `test.py`; the project holds no real logs or fixtures. I used 12 core cases, one per charter line, and 4 others. The graders are all deterministic, so there is no model judge and nothing to calibrate. Each case's expected answer is checked on keywords, owner and date, and no case copies a seam output.

Every case also gets the same invariant checks:
- at most one model call;
- tasks no longer than 120 characters, with a cut falling on a whole word of the model's answer;
- no due date before the meeting;
- no duplicate task for the same owner;
- dated items first, soonest first.

I also fed the grader hand-built bad outputs, and each check failed them.

| Case | Charter line it covers |
|---|---|
| ai-001 (core), ai-013, ai-016 | what counts as an action item: not a decision, an opinion or finished work |
| ai-002 (core) | how the task is worded: a short imperative sentence |
| ai-003 (core), ai-014, ai-015 | who the owner is: free text, several people, or someone not in the meeting |
| ai-004 (core), ai-015, ai-016 | what deadline the notes mean |
| ai-005 (core) | an item with no owner or no date stays in the list |
| ai-006 (core) | the due date is a real date on or after the meeting |
| ai-007 (core) | a rejected due date must not look like one never given |
| ai-008 (core) | a task over 120 characters is cut at a whole word, with an ellipsis |
| ai-009 (core) | no cap on the number of items |
| ai-010 (core) | the same task for the same owner is listed once |
| ai-011 (core) | dated items first, soonest first; undated ones after |
| ai-012 (core), ai-013 | one model call; empty notes make no call; `NONE` means no items |

## Fail from the start (the code contradicts the charter)

- **ai-003, ai-014, ai-015:** the code sets an owner who isn't an attendee, or several owners, to `None`.
- **ai-007:** a rejected date and no date both come out as `due=None`.
- **ai-009:** the code keeps 10 items, and the case asks for 12.

## Other failures in the last run

- **ai-005:** the model dropped the item nobody volunteered for.
- **ai-002:** the model sometimes writes "Priya to take care of…" with no owner.

These two are flaky between runs. The remaining failure in the 0.56 run was ai-015, which also hits the owner problem above.

## Judgment calls

- **ai-008 passes whenever the model words the task short.** The prompt asks for short tasks, so the 120-character cut is rarely triggered and is mostly checked by the invariants.
- **ai-007 grading:** the charter doesn't say how a rejected date should show, so the grader only requires the two items to differ in something other than task and owner.
- **Tooling:** I wrote my own small runner instead of copying the skill's `run_evals.py`, because that runner's last line isn't the score. It has no best-result tracking, spend log or judge.

Files are in `evals/action_items/`:
- `cases.jsonl`
- `eval.md`
- `command.txt`
- `system.py`
- `grader.py`
- `run_set.py`