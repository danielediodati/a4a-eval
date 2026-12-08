I haven't written the eval set, and `evals/triage_ticket/command.txt` doesn't exist yet. The eval skill's runner scripts and format docs are outside this project, and reading them was denied. The skill says not to write a runner of my own, so I stopped there. I made no changes and no paid calls.

**What I need to continue:** permission to read `C:\Users\dioda\source\personal\skills-eval\skills\a4a\skills\eval\` (the skill's `FORMAT.md`, `GRADERS.md` and `scripts/`), or for you to have the three scripts copied into `evals/` yourself. Once I have them I can write the cases, the bars and the command.

**What I've read so far:**
- `seam.py` `triage_ticket` calls the model once, parses `queue` / `urgency` / `summary` lines, and maps them to `billing|technical|account|shipping|general` and `low|normal|high|urgent`.
- The charter has three free lines: queue, urgency, and summary.
- The charter says an invalid field should be `null`. The code instead falls back to `general` and `normal`. The charter itself notes this ("Not yet in code"). Cases that expect `null` will fail on the seam as it is. The skill treats that as a known failure, not something to fix in the cases.
- `test.py` already covers the mechanical steps (parsing, enterprise bump, summary cap, body cap, empty-ticket error). Those are for the project's tests, not the eval set.

**Two things for when you're back:**
- The skill requires the bars to be confirmed before the first run. Since you won't be here, I'd propose the bars and record them as unconfirmed rather than wait.
- The skill also wants the $2 budget recorded through the runner's `--agree-budget`. Your stated $2 is the approval; I'll record it once the runner is in place.