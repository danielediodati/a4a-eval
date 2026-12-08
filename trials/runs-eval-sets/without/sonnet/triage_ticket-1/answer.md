The eval set is written and runs. It has 30 cases, and on the current `seam.py` 22 pass and 8 fail.

The command is on the first line of `evals/triage_ticket/command.txt`:

```
python evals/triage_ticket/run.py
```

Run it from the project root. It prints `pass <id>` or `fail <id>` for each case. The cases are in `evals/triage_ticket/run.py`.

**The cases**
- **Real model (5 cases, `model_*`):** These send one ticket each to `claude -p --model claude-haiku-5-5` with no tools. There is one ticket each for billing, technical, account and shipping, plus one general ticket. The four unambiguous tickets must land in the right queue. All five must give a valid urgency, a one-line summary of at most 120 characters, and hours that match the urgency. I did not pin any urgency level, since the charter leaves that to the model. The paid calls cost well under the $2 budget. I ran the set twice, 5 calls each time.
- **Scripted answers (25 cases, `code_*`):** These cover the rules the code owns.
  - **`null` handling:** an invalid or missing queue or urgency becomes `null`, the other fields keep their value, and hours are `null` when urgency is.
  - **Enterprise rule:** enterprise tickets are raised one level, capped at `urgent`. Other tiers are not raised, and the tier never appears in the prompt.
  - **Summary:** the summary is one line, at most 120 characters, and falls back to the subject (also capped).
  - **Body cap:** the body is cut at the cap. I tested this with a 100,000-character body, so raising the cap won't break it.
  - **Empty tickets:** a ticket with neither subject nor body raises `ValueError` before any model call.
  - **Parsing and calls:** case, bold and list markers are read, the first occurrence of a field wins, and there is exactly one call with no retry.

**The 8 failures**
- **Defaults instead of `null` (6 cases):** `code_bad_queue_null`, `code_missing_queue_null`, `code_bad_urgency_null`, `code_missing_urgency_null`, `code_unusable_all_null` and `code_enterprise_null` fail because `seam.py` still substitutes `general` and `normal`. The charter says "Not yet in code" about this, so these are the changes the code still needs.
- **First occurrence wins:** `code_first_wins_even_if_invalid` fails for the same default-value reason. If the first `queue:` line is invalid, the result should be `null`, not the later valid one.
- **Bold summary:** `code_bold_summary` fails because `- **Summary:** text` comes out as `** text`. The parser leaves the closing `**` on the summary. This is a separate bug from the `null` ones.

I didn't change `seam.py`, `README.md` or `test.py`. `README.md` and `test.py` still describe the old default behaviour.