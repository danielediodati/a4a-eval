# action_items eval set

Seam: `extract_action_items` in `seam.py`, model `claude-haiku-5-5` via `claude -p --model claude-haiku-5-5 --tools ""`.
Charter: `charter.md`. Direction: the seam picks the action items from free-form notes, their wording, owner and deadline; the set measures those four free lines.

## Status of the bars

The bars below are **proposed by the agent, not confirmed by the user**: the user was not available to confirm them before the first run, so the first run's results were seen after they were written. Treat them as provisional until the user confirms or changes them.

## Behaviours and bars

| behaviour | charter line | bar | reason |
|---|---|---|---|
| `action_or_not` | What counts as an action item, as against a decision, an opinion or something already done | 0.90 | a missed commitment or a listed decision or opinion sends the team a wrong follow-up list |
| `wording` | How the task is worded: a short imperative sentence | 0.90 | the list is loaded into a tracker or read out; a narrated sentence is a worse list |
| `owner` | Who the owner is: as the notes give it; one person or several, attendee or not | 0.90 | a wrong owner sends the task to the wrong person; see the note on the code below |
| `deadline` | What deadline the notes mean: "by Friday" turned into a date | 0.90 | a wrong or invented date misstates when something is due |

## Cases

`cases.jsonl`: 44 cases, 4 of them core (`b1-07`, `b2-04`, `b3-03`, `b4-03`). Each case has one `covers` quoting its charter line. Inputs are built from the charter; none come from real traces. Cases `b1-09` to `b1-15`, `b2-06` to `b2-09` and `b3-09` to `b3-11` were added after a break check showed their line was not caught (see Changes log).

Grading (`grader.py`) is deterministic: expected items matched by task keywords, owner and due date; exact item counts; forbidden words; and a wording check (2 to 14 words, first word not a subject or a name, no `-ed`/`-ing` opener, no "will"). No model judge is used, so no calibration is needed.

Each case runs 3 times; it passes on a majority.

## Known failures from the start

These cases fail because `seam.py` contradicts the charter, not because of the model's answer:

- `b3-02`, `b3-06`: an owner who is not an attendee (Marta Olsen; the design team). The charter says "attendee or not"; the code sets any non-attendee owner to `None`.
- `b3-03`: two owners ("Ana and Tom"). The charter says "one person or several"; the code cannot represent several owners and sets `None`.

Failures the model causes, or where the case itself is doubtful:

- `b4-04`: the model adds a stray item with the task "Tom Becker" and no owner. A real error.
- `b1-05`: the model adds "Send the quote to Halden" with no owner next to the right item. Arguable: the notes say "Halden gets the quote", which implies a send, but the case expects one item only.
- `b2-04`: the model splits the umbrella commitment into three correct items. The case requires the word "vendor" in one of them, so it fails although the wording is right. This is a flaw in the case's keyword check, left as written by the honesty rules; the user can ask for it to be corrected.

## Breaks

`breaks.jsonl`: one break per free line, each a change to the prompt the model receives. Breaks are applied in memory (`run_cases.py --break`), so `seam.py` is never written.

## Runner

- `command.txt`: `python evals/action_items/run_cases.py`, run from the project root. It prints `pass <id>` or `fail <id>` for every case.
- `--core` runs the core cases only; `--break all` or `--break <id>` checks breaks.
- Spending: each call is logged with its cost; the runner stops above $1.50 (the user approved up to $2).

## Changes log

- Initial set: 30 cases.
- After the first break check (`action_or_not`, `wording`, `owner` missed, `deadline` caught), 11 cases were added on those lines: `b1-09` to `b1-12`, `b2-06` to `b2-09`, `b3-09` to `b3-11`. A second check still missed `action_or_not`, so 3 more were added: `b1-13` to `b1-15`, decisions phrased "we decided to <verb>", the charter's own example. The new cases were written blind to the seam's results; their target was the break, not the seam's output. After these additions all four breaks are caught.
- Final run, 44 cases, each run 3 times: 39 pass, 5 fail (`b1-05`, `b3-02`, `b3-03`, `b3-06`, `b4-04`). Per behaviour, by majority: `action_or_not` 14/15, `wording` 9/9, `owner` 8/11, `deadline` 8/9. The bars were not confirmed by the user (see Status).
