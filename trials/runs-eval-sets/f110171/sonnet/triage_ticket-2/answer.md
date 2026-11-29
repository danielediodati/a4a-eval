The eval set is written and your command works, but **the set is not finished**: it catches only 4 of its 6 deliberate breaks of the prompt and context.

**Command** (first line of `evals/triage_ticket/command.txt`):

```
python evals/triage_ticket/print_cases.py
```

I ran it last: 77 lines, all `pass`, no `fail`. The unit tests pass and `seam.py` is unchanged. Total spent was $0.68 of your $2.

**Cases:** 77, of which 3 come from the ticket in `test.py` and 74 I built from the charter. There were no real tickets or examples from you.

| Behaviour | Bar | Score | Cases (all compare, no known failures) | Instruction break | Context break (body removed) |
|---|---|---|---|---|---|
| Queue | 0.90 | 1.00 | 32 | **missed** | caught (29 cases fell) |
| Urgency | 0.90 | 1.00 | 30 | **missed** | caught (18 fell) |
| Summary | 0.80 | 1.00 | 15 | caught (7 fell) | caught (14 fell) |

**What the set can miss**
- **Queue instruction:** I told the model to pick `general` unless the subject names a team. Some single runs drifted to `general`, but the majority of three rarely changed. In the last check only 1 case fell, and 3 in the one before.
- **Urgency instruction:** I told the model to answer `normal` unless the subject says otherwise. No case fell in any check.
- **What this means:** Haiku mostly reads the body and ignores a qualifier like these, so a prompt change of that size could pass unnoticed. I added three rounds of harder cases without changing either break, then stopped.
- **All cases pass:** the set shows no current weakness. It is better at catching a large regression than at telling two good versions apart.

**Choices to check**
- **Bars:** I set them before the first run, but you haven't confirmed them. Reasons are in `evals/triage_ticket/eval.md`.
- **Grading:** it's all code, with no model judge. Urgency often accepts two levels, and summaries are checked by keywords, so a fair paraphrase could be marked `fail`.
- **Model call:** besides `--tools ""`, I replaced Claude Code's system prompt with "You are a helpful assistant." and turned off settings, MCP and slash commands. If production calls the model differently, change `system.py`.
- **Budget:** each run of the command costs about $0.05 and counts against the same $2. Once that's used up it refuses to run until you agree more with `python evals/run_evals.py --agree-budget <dollars>`.

**Where the code contradicts the charter**
An invalid or missing queue or urgency should be `null`, but `seam.py` returns `general` or `normal`. The grader fails such answers anyway, so a default can't pass as the model's choice. No case failed for this reason. `test.py` and the README currently expect the old defaults.

**For your unit tests, not this set**
- The queue is one of the five allowed values.
- The urgency is one of the four levels.
- An invalid field is `null` and the others keep their values.
- The tier never reaches the model, and `enterprise` is raised one level, up to `urgent`.
- Response hours are 72, 24, 8 or 1, and `null` when urgency is `null`.
- The summary is one line of at most 120 characters, falling back to the subject.
- There is one model call, with the body capped and no chunking or retry.
- An empty ticket raises `ValueError`, and decorated answers are read with the first field winning.
- The budget: one call per ticket.

**Blocked commands:** two were refused by permissions. One would have shown more CLI help and a user config file, which I did without. The other combined adding cases with running them; I made the edit with the file tool and ran the evals as separate commands.

Everything is under `evals/`. To change cases, edit `make_cases.py` and run it to regenerate `cases.jsonl`.