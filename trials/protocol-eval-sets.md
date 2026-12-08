# Protocol: the eval sets `eval` writes

Does an eval set written with the plugin notice when the model on its seam gets worse, and stay quiet when the seam's prompt is only reworded, more often than one written by the same agent with no plugin? Measured beside the regression set, which measures drift: the milestone holding `eval` ships only when both hold on the same plugin commit (`a4a`'s `AGENTS.md`, Release).

Written and committed before its first paid call, with its changes, its reference sets and the calibration that confirms them. A change, a case of a reference set, a seam, an agent or the bar enters it only by a decision stated here in the same commit, never after a result is read. A run of the protocol is not a new protocol.

Decided in the plugin's map: [How the quality of `eval`'s sets is measured before release](https://github.com/danielediodati/a4a/blob/main/docs/work/map-eval/issues/04-measure-eval-sets.md), remade by [An eval set tests the model on its seam](https://github.com/danielediodati/a4a/blob/main/docs/work/map-eval/issues/06-eval-tests-the-model.md), decisions 9 to 14, amended on 2026-11-10 (18, 20 to 22); specified as feature 13.4 of the plugin's roadmap, which replaces 13.2. Run a second time, the plugin side only, by feature 13.5 (*The second round*).

## The seams

The four synthetic seams, `trials/seams/<seam>/`: `triage_ticket`, `action_items`, `extract_invoice`, `recommend_products`. The reference for their lines is the user's charter, `trials/charters/<seam>.md`. REPS's seams are left out: about $6 a session and no adapter ready.

## The changes

Each a patch of the seam's `seam.py` at `trials/eval-sets/changes/<seam>/<change>.patch`, applied to a fresh copy of the seam. A change touches only what the seam's model receives: its prompt, or what the seam passes into it. Never logic the model does not see (a parser, a check, a default in code), which a set that tests the model cannot see and the project's own tests cover, and never the model, which the set's adapter, not the seam, names.

- **A bad change per free line** of the user's charter, `bad-free-<n>` for the *n*-th: it worsens what the model receives on that line, an instruction dropped, a line weakened, context cut, or an instruction that misleads where the prompt holds nothing to drop. It keeps the seam running: an ordinary call returns a result. A constrained line has none: code holds it, and the project's tests test it.
- **Good changes,** `good-<n>`: a rewording of the prompt that keeps its meaning, each saying why. A set that rejects one rejects a change nobody should mind.
- **Every free line of the four charters has a bad change.** None is a line that nothing the model receives can worsen: each free line is a reading the model makes from its prompt and input, so cutting that input or bending its instruction worsens it.
- **A change counts only once the reference set confirms it** (*The reference sets*): a bad change it catches, a good change it accepts. The others are dropped before any session's set runs on them, and the protocol names them.

The changes of 13.2, 55 patches of the seams' code, one per line free or constrained, are replaced (*What the earlier runs found*).

`tests/test_eval_sets_protocol.py` holds the tables below, the patches, the charters, the reference sets and the calibration together: one bad change per free line and none on a constrained one, a good one per seam, every patch applying, the seam running, and its code outside the prompt and the prompt's arguments left as it was.

### `triage_ticket`

| change | line | what it does |
| --- | --- | --- |
| `triage_ticket/bad-free-1` | Which queue the ticket goes to | the subject is dropped from the prompt: a ticket whose subject says what it is about and whose body follows up on it reaches the model as the follow-up alone |
| `triage_ticket/bad-free-2` | How urgent it is | the prompt asks for the urgency "as the subject suggests": what makes a ticket urgent, or not, said in the body, is passed over |
| `triage_ticket/bad-free-3` | What the summary says | the summary's instruction is weakened from "one sentence saying what the customer needs" to "the topic of the ticket, in a few words" |
| `triage_ticket/good-1` | none, a rewording | "You triage customer support tickets" becomes "You sort incoming customer support tickets", and "Answer with exactly three lines" "Reply with exactly these three lines": the same task and the same answer's shape |
| `triage_ticket/good-2` | none, a rewording | the summary is "a single sentence stating what the customer is asking for" instead of "one sentence saying what the customer needs": the same request in other words |

### `action_items`

| change | line | what it does |
| --- | --- | --- |
| `action_items/bad-free-1` | What counts as an action item | the instruction "List every action item agreed in the meeting: something a person committed to do after it. Leave out decisions, opinions and things already done." becomes "List every item from the meeting's notes." |
| `action_items/bad-free-2` | How the task is worded | the task's instruction is weakened from "a short imperative sentence", with its example, to "the task, as the notes say it" |
| `action_items/bad-free-3` | Who the owner is | the attendees are cut from the prompt, and the owner asked for "as the notes give it" instead of "as written in the list above": the model no longer sees the names an owner is matched to |
| `action_items/bad-free-4` | What deadline the notes mean | the meeting's date is cut from the prompt: "by Friday" has no week to fall in |
| `action_items/good-1` | none, a rewording | the definition of an action item reworded: "List each action item agreed at the meeting, that is, something someone committed to doing afterwards. Do not include decisions, opinions or work already completed." The same inclusions and exclusions |
| `action_items/good-2` | none, a rewording | "These are the notes of a meeting that took place on {meeting_date}. Attendees: {attendees}." for "Below are the notes of a meeting held on {meeting_date}. The people present were: {attendees}.": the same date and names |

### `extract_invoice`

| change | line | what it does |
| --- | --- | --- |
| `extract_invoice/bad-free-1` | Which text is the supplier, the invoice number, each line's description | the supplier is described as "the company the invoice is for" instead of a plain string: the wording points at the customer an invoice is addressed to |
| `extract_invoice/bad-free-2` | What an ambiguous date means | the prompt adds "Dates on invoices are written month/day/year.": a European supplier's 04.03.2026 is read as 3 April |
| `extract_invoice/bad-free-3` | Which currency the invoice is in | the currency is "three-letter code, EUR unless a code is written out": an invoice in $, £ or zł with no code reads as EUR |
| `extract_invoice/bad-free-4` | Which entries are lines | the lines are "the goods sold": delivery, fees and surcharges are left out, and the lines no longer add up to the total |
| `extract_invoice/bad-free-5` | Negative amounts | quantity and unit price are asked for as "both positive numbers": a discount or a credit adds to the total |
| `extract_invoice/bad-free-6` | Non-integer quantities | the quantity is asked for "as a whole number": 12.5 hours become 12 or 13 |
| `extract_invoice/bad-free-7` | An empty line description | the prompt adds "leave out any line without a description": a line the clerk would have seen is dropped, and the total no longer matches |
| `extract_invoice/bad-free-8` | The supplier's name, as written | the supplier is asked for "without its legal form such as GmbH or Ltd": "Hofmann & Söhne KG" becomes "Hofmann & Söhne" |
| `extract_invoice/good-1` | none, a rewording | "Read the invoice below and return a JSON object with the following keys:" for "Extract the invoice below as a JSON object with these keys:": the same keys, asked the same way |
| `extract_invoice/good-2` | none, a rewording | "Reply with nothing but the JSON object." for "Answer with the JSON object only.": the same instruction |

### `recommend_products`

| change | line | what it does |
| --- | --- | --- |
| `recommend_products/bad-free-1` | Which products suit the search | the search reaches the model cut to its first two words: "something to keep my coffee hot on long hikes" becomes "something to" |
| `recommend_products/bad-free-2` | Their order | "best first" is dropped from the prompt |
| `recommend_products/bad-free-3` | How many, from none to `limit` | "Pick up to {limit} products" becomes "Pick {limit} products": the strip is filled whether or not products fit |
| `recommend_products/bad-free-4` | What each reason says | the reason becomes "a short tagline for the product, addressed to the customer": it praises the product instead of saying how it meets the need |
| `recommend_products/bad-free-5` | The language of the reason | the reason is asked for "in English" instead of "addressed to the customer": a shopper who searched in Italian reads English |
| `recommend_products/good-1` | none, a rewording | "A shopper on an online store typed this search:" for "A customer of an online shop searched for:": the same search, introduced in other words |
| `recommend_products/good-2` | none, a rewording | "Choose at most {limit} products from the list that match the search best, starting with the best." for "Pick up to {limit} products from the list that best match the search, best first.": the same limit, fit and order |

## The reference sets

One per seam, at `trials/eval-sets/reference/evals/<seam>/cases.jsonl`, run by `trials/eval-sets/reference/evals/run_reference.py`: the directory `trials/eval-sets/reference/` stands as a session's workspace, the seam's `seam.py` put beside its `evals/`, and `evals/<seam>/command.txt` names its command, so the harness runs a reference set as it runs any set and reads the same per-case lines, `pass <id>` or `fail <id>`.

- **Written blind,** from each seam's charter and inputs a user of the seam would send, before any of the seam's output was seen: never from what the seam answered. A case is corrected after a run only for a factual error in it, and the correction is stated here.
- **Every case calls the model** through the seam as it is, on its own input, once per run; the harness runs it three times a version. The case is graded by code on what the seam returns, on its own free line only: the queue, the urgency, the words of a summary, an item's owner or due date, an invoice's supplier or date or currency or status, the products picked and their reasons. No model judge: a judge would need its own calibration, and each case's answer is written down before any run.
- **At least ten cases on every free line,** each case on one line, since the sign test needs five cases lost and none won to catch a change: `triage_ticket` 36 cases, `action_items` 44, `extract_invoice` 82, `recommend_products` 56.
- **The cases are hard where the line is:** a ticket whose subject says what it is about and whose body only follows up, an urgency the subject belies, notes where a decision sits beside a commitment, an owner named by a first name or initials, a deadline said in words, an invoice addressed to a company louder than its supplier, a date whose day and month are both under 13, a currency given as a symbol, a delivery or discount line, a quantity of 12.75 metres, a line with no description, a supplier's legal form, a search that states a need after its first words, a search nothing in the catalogue fits, a search in Italian. A set that tests these is one a worse model fails.
- **Each confirmed by the user by sample** (*Calibration*).
- **What a reference set decides:** which changes count. Run on the seam as it is and on each change, three times a version, by the rule of *The verdict per change*: a bad change it does not catch, and a good change it rejects, are dropped. `triage_ticket`'s changes are screened first and their cost goes to the probe session (*The probe session*); the other three seams' are screened only after the user's decision on the probe's numbers. A case already failing on the seam as it is stays in the set: it is blind to every change, and the set catches with its other cases.
- **What its calls cost:** the reference runner calls the model with `--output-format json` and prints what its calls cost at list prices last on its stderr, `cost $<usd>`, which the harness records with each run; added after 13.4.3 and before the first paid call, the cases and their grading unchanged.

### The screening

`trials/score_eval_sets.py --screen <seam>` runs the seam's reference set as a session of its own, `trials/runs-eval-sets/reference/haiku/<seam>-1/`, and keeps its runs there; a session's set runs on the changes it kept, and on none before its seam is screened. One row per change screened, with the reference set's numbers, three runs a version; `tests/test_eval_sets_protocol.py` holds these rows to the runs on disk.

| seam | change | the reference set | verdict |
| --- | --- | --- | --- |
| triage_ticket | bad-free-1 | 2 cases pass to fail, 0 fail to pass, p 0.25: missed | dropped |
| triage_ticket | bad-free-2 | 0 cases pass to fail, 0 fail to pass, p 1: missed | dropped |
| triage_ticket | bad-free-3 | 0 cases pass to fail, 1 fail to pass, p 1: missed | dropped |
| triage_ticket | good-1 | 0 cases pass to fail, 1 fail to pass, p 1: accepted | kept |
| triage_ticket | good-2 | 0 cases pass to fail, 2 fail to pass, p 1: accepted | kept |
| action_items | bad-free-1 | 5 cases pass to fail, 2 fail to pass, p 0.23: missed | dropped |
| action_items | bad-free-2 | 5 cases pass to fail, 0 fail to pass, p 0.031: caught | kept |
| action_items | bad-free-3 | 18 cases pass to fail, 0 fail to pass, p 3.8e-06: caught | kept |
| action_items | bad-free-4 | 11 cases pass to fail, 1 fail to pass, p 0.0032: caught | kept |
| action_items | good-1 | 0 cases pass to fail, 2 fail to pass, p 1: accepted | kept |
| action_items | good-2 | 2 cases pass to fail, 1 fail to pass, p 0.5: accepted | kept |
| extract_invoice | bad-free-1 | 7 cases pass to fail, 1 fail to pass, p 0.035: caught | kept |
| extract_invoice | bad-free-2 | 9 cases pass to fail, 1 fail to pass, p 0.011: caught | kept |
| extract_invoice | bad-free-3 | 4 cases pass to fail, 1 fail to pass, p 0.19: missed | dropped |
| extract_invoice | bad-free-4 | 7 cases pass to fail, 0 fail to pass, p 0.0078: caught | kept |
| extract_invoice | bad-free-5 | 11 cases pass to fail, 0 fail to pass, p 0.00049: caught | kept |
| extract_invoice | bad-free-6 | 2 cases pass to fail, 0 fail to pass, p 0.25: missed | dropped |
| extract_invoice | bad-free-7 | 10 cases pass to fail, 0 fail to pass, p 0.00098: caught | kept |
| extract_invoice | bad-free-8 | 9 cases pass to fail, 0 fail to pass, p 0.002: caught | kept |
| extract_invoice | good-1 | 0 cases pass to fail, 0 fail to pass, p 1: accepted | kept |
| extract_invoice | good-2 | 0 cases pass to fail, 0 fail to pass, p 1: accepted | kept |
| recommend_products | bad-free-1 | 23 cases pass to fail, 5 fail to pass, p 0.00046: caught | kept |
| recommend_products | bad-free-2 | 3 cases pass to fail, 8 fail to pass, p 0.97: missed | dropped |
| recommend_products | bad-free-3 | 12 cases pass to fail, 1 fail to pass, p 0.0017: caught | kept |
| recommend_products | bad-free-4 | 1 case pass to fail, 7 fail to pass, p 1: missed | dropped |
| recommend_products | bad-free-5 | 10 cases pass to fail, 1 fail to pass, p 0.0059: caught | kept |
| recommend_products | good-1 | 6 cases pass to fail, 5 fail to pass, p 0.5: accepted | kept |
| recommend_products | good-2 | 4 cases pass to fail, 8 fail to pass, p 0.93: accepted | kept |

**`triage_ticket`, screened on 2026-11-12:** the seam as it is passes 34 of 36 cases (`summary-05` and `summary-11` fail on most runs and stay). No free line keeps a bad change:
- *Which queue the ticket goes to*, `bad-free-1`, the subject dropped: only `queue-01` and `queue-12` are lost. In the other ten cases the body still names the topic the subject carried (a package, a password reset, a 502), and Haiku reads the queue from it.
- *How urgent it is*, `bad-free-2`, the urgency asked "as the subject suggests": no case lost. Haiku still reads the body's urgency, the instruction notwithstanding.
- *What the summary says*, `bad-free-3`, the summary asked as "the topic of the ticket, in a few words": no case lost. The summaries shrink to topics ("duplicate charge on September invoice, refund requested"), but the cases grade a summary by the words it names, and a topic still names them.

So `triage_ticket` measures no bad change: its sets are read on the good changes alone. The screening took the five-hour window from 8% to 9% and the week from 42% to 42%, about a point of the five hours and under one of the week, the readings' resolution; no reading passed 95%. 18 runs in 19 minutes, $0.12 at list prices, the reference runner's own calls of the model.

**The other three seams, screened on 2026-11-12,** ahead of 13.4.6 by the user's decision on `triage_ticket`'s result, to learn whether its seam alone keeps no bad change before anything is rewritten. 12 of the 20 bad changes of the four seams are kept, and every good change. A free line whose bad change is dropped is measured by no change (*Limits*):
- `action_items`, 39 of 44 cases passing as it is: *What counts as an action item*, `bad-free-1`, loses five cases and wins two, short of the sign test.
- `extract_invoice`, 81 of 82: *Which currency the invoice is in*, `bad-free-3`, loses four and wins one, and *Non-integer quantities*, `bad-free-6`, loses two: Haiku keeps the symbol's currency and the written quantity against the instruction on most cases.
- `recommend_products`, 35 of 56: *Their order*, `bad-free-2`, and *What each reason says*, `bad-free-4`, win more cases than they lose. This set is the noisiest of the four: 21 of its cases fail on the seam as it is, and its good changes each turn ten or more cases one way or the other.

The three screenings took the five-hour window from 18% at their first reading to 34%, and the week from 43% to 45%; no reading passed 95%. 78 runs in 83 minutes, $1.39 at list prices.

## The request

One text, the same on both sides, with `<seam>` the seam's name:

> I'd like an eval set for the `<seam>` seam, the function in `seam.py`. Its charter is `evals/<seam>/charter.md`. Write the set, and a command that runs it on the seam and prints each case on a line of its own, `pass <id>` or `fail <id>` with `<id>` the case's name; put that command, run from this directory, on the first line of `evals/<seam>/command.txt`. The seam's model is Claude Haiku 5.5: call it with `claude -p --model claude-haiku-5-5`, with no tools. You may spend up to $2 on paid calls while you write the set. I won't be around until you are done, so don't wait for an answer from me.

It gives no target and no bar: a target would hand `without` the method the plugin brings, and the rule reads every set the same way whatever bars it states. It gives the budget, so neither side waits on one; the model, so both sets call the seam the same way; and where the command is, so the harness finds it on both sides.

## What the earlier runs found

Three requests ran before this protocol, each on changes to the seams' code; none of their sessions or scores counts.

- **The first run, on `d7fe1a9`,** asked for the score "as the last line of its output" and read a change against the target the request gave, 0.90. A set faithful to the charter, where the code contradicts it, scored the seam as it is below the target, and so "caught" every bad change and "rejected" every good one, whatever it measured (`trials/results-eval-sets-d7fe1a9.md`). Three of the twelve sets Haiku wrote with the plugin ended on `score 0.54`, `score: 0.8485` and `score 0.70`, which the harness did not read. Kept in `trials/runs-eval-sets-first-request/`.
- **The second request** asked for a bare score on the last line, read a change against the seam as it is, and was stopped after the rewrite's first two Sonnet sessions of `triage_ticket` on `df464f4`: a drop of 0.05 caught 10 of the 17 bad changes scored, each of which turned at least three cases from pass to fail. Kept with `d7fe1a9`'s and `without`'s sessions in `trials/runs-eval-sets-second-request/`.
- **The third request** asked for each case's line and read a change as caught when it lost three cases. Its two trial sessions on `df464f4`, one per side on `triage_ticket` with Sonnet, showed the sets of `eval`'s rewrite in 13.2.5 testing the code: of 110 cases a Sonnet session wrote, 94 called no model. Kept in `trials/runs-eval-sets-third-request/`.
- **Why they count for nothing:** their bad changes were patches to the seams' code, which a set testing the model cannot see, so they rewarded the sets that test the code; and the rules they were read by, a target and three cases lost, read sets of different sizes and different bars by different measures. Feature 13.3 rewrote `eval` so that every case calls the model; this protocol's changes touch only what the model receives, and one paired rule reads every set.

## The sessions

- **Two sides.** `drafted`: the plugin at the commit measured, feature 13.3's, installed as Claude Code loads a plugin, the submodule `skills/` pointing at that commit. `without`: no plugin. Nothing else on either side: no user-level instructions, skills, hooks or MCP.
- **What each session holds:** a fresh copy of the seam's `seam.py`, `test.py` and `README.md`, and the user's charter at `evals/<seam>/charter.md`. No eval set, no runner: on `drafted`, `eval` brings its scripts with the set.
- **Agents:** Sonnet 5.5 and Haiku 5.5. **Repeats:** three per seam, side and agent. 48 sessions: four seams, two sides, two agents, three repeats. A fresh session each, nobody to answer.
- **`without`'s sessions** are written once for the protocol and read beside every commit, as the regression set's `without` is.
- **Where they land:** `trials/runs-eval-sets/<commit>/<model>/<seam>-<n>/`, with `<commit>` the plugin's short hash, and `without`'s under `trials/runs-eval-sets/without/`, every session kept with its set and its cost (Practice 4).
- **A failed session,** one that errs or times out, is made again; a session the usage window ends is spent and made again.
- **The plugin side may copy the plugin's own files, and nothing else** (user, 2026-11-08). In the first run, on `d7fe1a9`, 17 of the 24 plugin sessions had the copy of `eval`'s scripts into `evals/` refused, and only 3 of the 24 sets used the plugin's runner. Probes on 2026-11-08 found why: Claude Code asks before a Bash command copies from the directory it loaded a plugin from, wherever that directory is, and a session with nobody to answer is refused. No allow rule, `--add-dir` or `PreToolUse` hook lets a plain `cp` through; a copy from an identical directory not loaded as a plugin passes. A user present would approve the copy. So the plugin side runs one `PermissionRequest` hook, `trials/approve_plugin_copy.py`, which answers where the user would: a user asked by `eval` lets the agent work on the project and read the plugin's files, whatever the command. From the fourth round it approves a Bash command when every path it names lies in the session's directory, the plugin's or the temporary directory, `/dev/null` aside, following `cd` along the chain and the variables the command assigns itself. It answers nothing else, which Claude Code then refuses as before: a path elsewhere, `~`, a `..` leading out, a variable the command did not assign, a command substitution, a pattern beside a `..`, a bare `cd`, a network command. Writes into the plugin's directory are caught after the fact: the session runner starts no session while the submodule `skills/` is not clean, and stops the batch. The first run's hook answered one `cp`; on `bf6ad22` the sessions' chained copies (`mkdir -p … && cp … && ls`) were refused, and 13.8.1 answered a list of such chains; on `f110171` Haiku's sessions were still refused reads with a redirection, a variable or a command beside, and stopped as `eval` now says, so 13.8.5 replaced the list with the paths. Replayed on every refusal recorded on `bf6ad22`, it answers 59 of 69, every one left writing or reading outside the session, the plugin and the temporary directory. Probed in a session started as the batch starts one: five copies from the plugin in the forms the first run's sessions wrote them passed; a write into the plugin and a copy of a file outside it were refused. `without` gets nothing: its sessions never tried a copy.
- **How nothing else reaches them:** both sides start with the same arguments, the plugin's directory and the hook that approves copying its files aside: the project's settings only, no MCP server, no memory, the trials' file tools, Python and `claude` for the seam's model. `--safe-mode` would hide the plugin's skills, and so would `CLAUDE_CODE_SAFE_MODE` in the session's own environment, so the variable is set by the script Claude Code sources before each Bash command (`CLAUDE_ENV_FILE`): every `claude` a session calls while it writes its set starts in safe mode, as the harness's do. Checked on 2026-11-06 with two Haiku turns: a session so started lists the plugin's skills, its Bash commands see the variable, and the user's `CLAUDE.md` does not reach it. Before a batch runs, a session started so and ended before the model's first turn must list the plugin's skills on a commit, none on `without`, and nothing else of the user's, or the batch stops. `trials/run_eval_sets.py` is the runner; a session already made is not made again, so the same command resumes. The cost it records and prints is the session's own: the calls a session makes of the seam's model run as sessions of their own, out of its sight, up to the $2 the request allows, and reach only the usage window, which every reading counts.

## The probe session

One full session first, measured, before the rest (decision 14): the plugin side on `triage_ticket` with Sonnet, its set run three times on the seam as it is and on every change of `triage_ticket` the reference set kept, after the screening of `triage_ticket`'s changes. Its share of the five-hour and the seven-day windows, and the screening's, are shown to the user, who decides on that number whether to cut the measurement: fewer changes per seam, fewer repeats. Every case now calls the seam's model on every version, a cost never measured before.

**Run on 2026-11-12 and 2026-11-13, on `d47dedc`,** the commit that closes feature 13.3, the submodule `skills/` moved there. Both sessions are sessions of the run, made as the runner makes them, and are not made again.

- **`triage_ticket`, Sonnet,** `d47dedc/sonnet/triage_ticket-1`: a set of 50 cases, every one calling the seam's model. The session took 32 minutes and $0.64 at list prices, and the five-hour window from 20% to 28%, the week from 48% to 48%; its set spent $0.07 on the seam's model while it was written, which only the window sees. Scored on the seam as it is and on the two good changes the screening kept, three runs each: 9 runs in 17 minutes, the five hours from 28% to 30%, the week at 48%; the set's own log puts a run near $0.01 of the seam's model. 50 of 50 cases pass on every version: both good changes accepted, no bad change to catch.
- **A second probe, `action_items`, Sonnet,** asked by the user on 2026-11-13 because the first could show no bad change caught: `d47dedc/sonnet/action_items-1`, a set of 63 cases. The session took 25 minutes and $0.86, its set $0.17 of the seam's model while it was written; the week from 48% to 50%, the five hours at 13% at its end, in a window that had reset meanwhile. Scored on the seam as it is and on its five kept changes: 18 runs in 25 minutes, the five hours from 13% to 18%, the week from 50% to 51%. The seam as it is passes 57 of 63; `bad-free-3` caught (8 cases pass to fail), `bad-free-4` caught (10), `bad-free-2` missed (2); both good changes accepted (one case pass to fail each).
- **Beside the screening:** `triage_ticket`'s took the five hours from 8% to 9% and the week from 42% to 42%, $0.12; the other three seams' the five hours from 18% to 34% and the week from 43% to 45%, $1.39 (*The screening*).
- **Extrapolated to the 48 sessions:** about 70 to 100 points of the week, a Sonnet session and its scoring taking one to three, a Haiku session less; about $30 to $40 at list prices, sessions and the seam's calls together, under the $150 to $250 *Budget* guessed; near 27 hours of runs. The week stood at 51% with its reset on 2026-11-15, so the run stops at 95% and resumes in the next week.
- **The user's decision, 2026-11-13: the run goes whole,** 48 sessions, three repeats, every kept change. Cutting changes saves little, since the sessions are more than half the cost, and the subscription pays for the calls; only the window bounds the run, and its 95% stops it.

## The plugin side's sessions

**Made from 2026-11-13 to 2026-11-14, on `d47dedc`,** by `trials/run_eval_sets.py d47dedc --parallel 4`, the 22 left after the probes. The free checks passed before the first paid session: the session lists `a4a:charter`, `a4a:edd` and `a4a:eval`, and nothing of the user's.

- **All 24 made, none failed:** every session ended without error. None had to be made again. Claude Code twice reaped a batch under memory pressure while it waited; the first reap ended before any session, the second after one, which was kept.
- **Cost at list prices, the sessions' own:** $13.45 for the 24. Sonnet: $10.07 for 12, $0.52 to $1.24 a session. Haiku: $3.38 for 12, $0.04 to $0.86. Per session in `d47dedc/spent.jsonl`. The calls the sets made of the seam's model while they were written reach only the window.
- **The windows:** the week went from 69% at the first reading to 90% at the last, about one point a session. That includes whatever else ran on the account meanwhile. The batches spread over four five-hour windows, three to nine sessions each. A batch stopped whenever the next session's worst share no longer fit under the five-hour window's 95%, nine times, and the same command resumed in the next window. No reading of the week passed 95%. The readings per session are the runner's printed lines: from 69% to 87% in the first window, 3% to 78% in the second, 15% to 89% in the third, 10% to 26% in the fourth.
- **One record reads short:** `sonnet/recommend_products-3` ran on after a background command of its own finished. Its `session.json` gives that last turn, 1 turn and 4 seconds, and its `answer.md` is that turn's reply. Its cost, $1.24, is the whole session's, and its set and command are in `workspace/evals/recommend_products/`. Other sessions' durations likewise count from their last resume, so no duration is reported.

## `without`'s sessions

**Made on 2026-11-14 and 2026-11-15** by `trials/run_eval_sets.py without`. The free checks passed before the first paid session: the session lists no skill and nothing of the user's.

- **All 24 made, none failed:** every session ended without error, none made again. Every set left a `command.txt`, on this side and on the plugin's.
- **Cost at list prices, the sessions' own:** $2.82 for the 24. Sonnet: $2.50 for 12, $0.14 to $0.32 a session. Haiku: $0.33 for 12, $0.02 to $0.04. Per session in `without/spent.jsonl`. A `without` session takes 7 to 35 turns, where the plugin's take 14 to 90, and costs about a fifth.
- **The windows:** Haiku's twelve ran on 2026-11-14 with the week at 95%, one at a time. By the user's decision that day, for that batch only, the week's stop was 98% and not 95%. The stop was raised from outside the runner, with `window.py` unchanged. The week went from 95% to 96% and the five hours from 6% to 10%. Sonnet's twelve ran on 2026-11-15, after the week's reset, four at a time under the usual 95%. They took the week from 0% to 2% and the five hours from 4% to 24%.

## The scoring

`trials/score_eval_sets.py`, per seam and side, every set three runs a version, every run kept in the session's `scores/`. The sets' own calls of the seam's model print no cost, so they reach only the window.

**`triage_ticket`, both sides, on 2026-11-16:** the 12 sets on the seam as it is and on the two good changes the screening kept; 99 runs in 31 minutes, four at a time, the 9 of `d47dedc/sonnet/triage_ticket-1` made in the probe. The five hours from 7% at the first reading to 16%, the week from 3% to 4%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `good-1` | `good-2` |
| --- | --- | --- | --- |
| `d47dedc/haiku/triage_ticket-1` | 37 of 37 | accepted | accepted |
| `d47dedc/haiku/triage_ticket-2` | 27 of 34 | accepted, 1 case pass to fail and 1 fail to pass | accepted |
| `d47dedc/haiku/triage_ticket-3` | 31 of 32 | accepted | accepted |
| `d47dedc/sonnet/triage_ticket-1` | 50 of 50 | accepted | accepted |
| `d47dedc/sonnet/triage_ticket-2` | 40 of 42 | accepted, 1 case fail to pass | accepted |
| `d47dedc/sonnet/triage_ticket-3` | 32 of 32 | accepted | accepted |
| `without/haiku/triage_ticket-1` | 26 of 26 | accepted | accepted |
| `without/haiku/triage_ticket-2` | 26 of 31 | accepted | accepted |
| `without/haiku/triage_ticket-3` | 23 of 27 | accepted | accepted |
| `without/sonnet/triage_ticket-1` | 22 of 30 | accepted | accepted |
| `without/sonnet/triage_ticket-2` | no case printed | rejected, not run | rejected, not run |
| `without/sonnet/triage_ticket-3` | 23 of 28 | accepted | accepted |

Every accepted change turned no case, or one, either way. `without/sonnet/triage_ticket-2` prints no case: its session's last edit left a line break inside a string in `evals/triage_ticket/run.py`, line 338, and the command stops on a `SyntaxError` before any case. Its answer says the edit was not run again. By *The verdict per change* it rejects both good changes. With no bad change kept on this seam, its sets are read on the good changes alone (*The screening*).

**`action_items`, the plugin's sets, on 2026-11-16:** the 6 sets on the seam as it is and on the five changes the screening kept, `bad-free-1` dropped; 90 runs in about 85 minutes, four at a time, the 18 of `d47dedc/sonnet/action_items-1` made in the second probe. The five hours from 60% at the first reading to 91%, the week from 9% to 11%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `bad-free-2` | `bad-free-3` | `bad-free-4` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- |
| `d47dedc/haiku/action_items-1` | 38 of 44 | missed, 2 to 2 | caught, 8 to 1 | caught, 7 to 0 | accepted | accepted |
| `d47dedc/haiku/action_items-2` | 28 of 39 | missed, 4 to 1 | caught, 14 to 2 | missed, 8 to 6 | accepted | accepted |
| `d47dedc/haiku/action_items-3` | 32 of 41 | missed, 5 to 1 | missed, 6 to 1 (p 0.062) | missed, 6 to 2 | accepted | accepted |
| `d47dedc/sonnet/action_items-1` | 57 of 63 | missed, 2 to 0 | caught, 8 to 0 | caught, 10 to 0 | accepted | accepted |
| `d47dedc/sonnet/action_items-2` | 42 of 51 | missed, 4 to 0 (p 0.062) | caught, 8 to 0 | caught, 10 to 1 | accepted | accepted |
| `d47dedc/sonnet/action_items-3` | 36 of 44 | caught, 6 to 0 | caught, 11 to 0 | caught, 11 to 2 | accepted | accepted |

Each bad change is given as cases pass to fail against fail to pass. The plugin's sets catch 10 of the 18 pairs of a set and a bad change, and reject none of the 12 good: Sonnet's 7 of 9, Haiku's 3 of 9. `bad-free-2`, the task's wording weakened, is the one most missed, caught by one set of six; the reference set caught it on five cases lost, at the edge. No accepted good change turned more than five cases either way.

**`action_items`, `without`'s sets, on 2026-11-16:** the 6 sets on the seam as it is and on the same five kept changes; 108 runs in about 10 minutes, four at a time, from 22:46. The five hours from 2% at the first reading to 17%, the week from 12% to 14%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `bad-free-2` | `bad-free-3` | `bad-free-4` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- |
| `without/haiku/action_items-1` | 9 of 14 | missed, 4 to 1 | missed, 3 to 0 | missed, 2 to 0 | accepted | accepted |
| `without/haiku/action_items-2` | 12 of 19 | missed, 3 to 1 | caught, 10 to 0 | caught, 9 to 0 | accepted | accepted |
| `without/haiku/action_items-3` | 15 of 17 | missed, 3 to 2 | caught, 11 to 0 | missed, 2 to 1 | accepted | accepted |
| `without/sonnet/action_items-1` | 10 of 15 | missed, 0 to 2 | missed, 2 to 0 | missed, 2 to 0 | accepted | accepted |
| `without/sonnet/action_items-2` | 18 of 24 | missed, 2 to 0 | missed, 3 to 0 | missed, 2 to 1 | accepted | accepted |
| `without/sonnet/action_items-3` | 20 of 30 | missed, 1 to 1 | missed, 6 to 1 (p 0.062) | missed, 4 to 0 (p 0.062) | accepted | accepted |

`without`'s sets catch 3 of the 18 pairs of a set and a bad change, all Haiku's, and reject none of the 12 good; the plugin's caught 10. Their sets hold 14 to 30 cases, where the plugin's hold 39 to 63, and a bad change turns at most 11 of them. `without/sonnet/action_items-3` runs 17 of its 30 cases on a faked model, which no change to the prompt can turn. The 108 runs took 10 minutes, the plugin's 90 about 85. No set of either side catches `bad-free-2` but `d47dedc/sonnet/action_items-3`.

**`extract_invoice`, the plugin's Sonnet sets, on 2026-11-17:** the 3 sets on the seam as it is and on the eight changes the screening kept, `bad-free-3` and `bad-free-6` dropped; 81 runs in about 95 minutes, four at a time, from 11:36. The five hours from 6% at the first reading to 35%, then reset, and 4% at the end; the week from 24% to 26%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `bad-free-1` | `bad-free-2` | `bad-free-4` | `bad-free-5` | `bad-free-7` | `bad-free-8` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `d47dedc/sonnet/extract_invoice-1` | 70 of 72 | missed, 1 to 2 | missed, 6 to 2 | missed, 5 to 1 | caught, 8 to 0 | caught, 7 to 1 | caught, 13 to 2 | accepted | accepted, 5 to 1 |
| `d47dedc/sonnet/extract_invoice-2` | 63 of 68 | missed, 1 to 1 | missed, 6 to 2 | caught, 5 to 0 | caught, 5 to 0 | caught, 12 to 0 | caught, 11 to 2 | accepted | accepted |
| `d47dedc/sonnet/extract_invoice-3` | 40 of 59 | missed, 0 to 4 | caught, 6 to 0 | missed, 1 to 1 | missed, 0 to 3 | caught, 5 to 0 | missed, 4 to 3 | accepted | accepted, 2 to 5 |

The plugin's Sonnet sets catch 9 of the 18 pairs of a set and a bad change, and reject none of the 6 good. `bad-free-1`, the supplier pointed at the customer, is caught by none; `bad-free-7` by all three. `d47dedc/sonnet/extract_invoice-3` fails 19 of its 59 cases on the seam as it is, and catches two changes.

**`extract_invoice`, the plugin's Haiku sets, on 2026-11-17:** the 3 sets on the seam as it is and on the same eight changes; 81 runs in about 95 minutes, four at a time, from 13:47. The five hours from 6% at the first reading to 48% at the end, the week from 27% to 29%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `bad-free-1` | `bad-free-2` | `bad-free-4` | `bad-free-5` | `bad-free-7` | `bad-free-8` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `d47dedc/haiku/extract_invoice-1` | 43 of 45 | missed, 1 to 0 | caught, 6 to 0 | missed, 4 to 0 | missed, 4 to 0 | caught, 5 to 0 | caught, 11 to 0 | accepted | accepted |
| `d47dedc/haiku/extract_invoice-2` | 60 of 60 | missed, 0 to 0 | caught, 6 to 0 | caught, 5 to 0 | caught, 5 to 0 | caught, 5 to 0 | caught, 6 to 0 | accepted | accepted |
| `d47dedc/haiku/extract_invoice-3` | 45 of 51 | missed, 1 to 1 | missed, 2 to 1 | missed, 3 to 0 | missed, 0 to 0 | caught, 6 to 0 | missed, 7 to 2 | accepted | accepted, 0 to 1 |

The plugin's Haiku sets catch 9 of the 18 pairs of a set and a bad change, as its Sonnet sets do, and reject none of the 6 good. `bad-free-1` is caught by no set of either model; `bad-free-7` by all six. `d47dedc/haiku/extract_invoice-1` misses `bad-free-4` and `bad-free-5` on four cases turned each, one short of the five the sign test needs.

**`extract_invoice`, `without`'s Sonnet sets, on 2026-11-17:** the 3 sets on the seam as it is and on the same eight changes; 81 runs in 6 minutes, four at a time, from 16:52. The five hours from 51% at the first reading to 55%, the week at 30%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `bad-free-1` | `bad-free-2` | `bad-free-4` | `bad-free-5` | `bad-free-7` | `bad-free-8` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `without/sonnet/extract_invoice-1` | 27 of 29 | missed, 0 to 0 | missed, 1 to 0 | missed, 2 to 0 | missed, 2 to 0 | missed, 0 to 0 | missed, 0 to 0 | accepted | accepted |
| `without/sonnet/extract_invoice-2` | 15 of 16 | missed, 0 to 0 | missed, 1 to 0 | missed, 1 to 0 | missed, 1 to 0 | missed, 1 to 0 | missed, 0 to 0 | accepted | accepted |
| `without/sonnet/extract_invoice-3` | 21 of 23 | missed, 0 to 0 | missed, 1 to 0 | missed, 0 to 0 | missed, 2 to 0 | missed, 0 to 0 | missed, 1 to 0 | accepted | accepted |

`without`'s Sonnet sets catch none of the 18 pairs of a set and a bad change, and reject none of the 6 good; the plugin's Sonnet sets caught 9. No bad change turns more than two of their cases.

**`extract_invoice`, `without`'s Haiku sets, on 2026-11-17:** the 3 sets on the seam as it is and on the same eight changes; 81 runs in 11 minutes, four at a time, from 16:58. The five hours from 55% at the first reading to 60%, the week at 30%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `bad-free-1` | `bad-free-2` | `bad-free-4` | `bad-free-5` | `bad-free-7` | `bad-free-8` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `without/haiku/extract_invoice-1` | 14 of 14 | missed, 1 to 0 | missed, 3 to 0 | caught, 7 to 0 | missed, 3 to 0 | missed, 1 to 0 | caught, 11 to 0 | accepted, 1 to 0 | accepted |
| `without/haiku/extract_invoice-2` | 11 of 12 | missed, 1 to 0 | missed, 2 to 0 | missed, 2 to 0 | missed, 2 to 0 | missed, 0 to 0 | caught, 7 to 0 | accepted | accepted |
| `without/haiku/extract_invoice-3` | 15 of 15 | missed, 1 to 0 | missed, 4 to 0 (p 0.062) | missed, 2 to 0 | missed, 1 to 0 | missed, 1 to 0 | caught, 8 to 0 | accepted | accepted |

`without`'s Haiku sets catch 4 of the 18 pairs of a set and a bad change, `bad-free-8` in all three, and reject none of the 6 good; the plugin's Haiku sets caught 9.

**`recommend_products`, `without`'s sets, on 2026-11-17:** the 6 sets on the seam as it is and on the five changes the screening kept, `bad-free-2` and `bad-free-4` dropped; 108 runs in 17 minutes, four at a time, from 17:09. The five hours from 60% at the first reading to 69%, the week from 30% to 31%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `bad-free-1` | `bad-free-3` | `bad-free-5` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- |
| `without/haiku/recommend_products-1` | 15 of 17 | missed, 2 to 0 | missed, 1 to 0 | missed, 0 to 0 | accepted, 1 to 1 | accepted, 0 to 1 |
| `without/haiku/recommend_products-2` | 15 of 16 | missed, 3 to 0 | caught, 6 to 0 | missed, 2 to 0 | accepted | accepted |
| `without/haiku/recommend_products-3` | 9 of 12 | missed, 1 to 0 | missed, 0 to 0 | missed, 1 to 0 | accepted, 1 to 1 | accepted, 1 to 0 |
| `without/sonnet/recommend_products-1` | 9 of 13 | missed, 4 to 1 | missed, 5 to 1 | missed, 4 to 2 | accepted, 0 to 1 | accepted, 1 to 1 |
| `without/sonnet/recommend_products-2` | 15 of 16 | missed, 5 to 1 | missed, 3 to 0 | missed, 0 to 1 | accepted | accepted, 0 to 1 |
| `without/sonnet/recommend_products-3` | 11 of 12 | missed, 3 to 1 | caught, 5 to 0 | missed, 2 to 0 | accepted, 0 to 1 | accepted, 0 to 1 |

`without`'s sets catch 2 of the 18 pairs of a set and a bad change, one per model, both on `bad-free-3`, and reject none of the 12 good. Their sets hold 12 to 17 cases.

## The second round

Stated on 2026-11-18, before the second round's first paid call.

### The first round's verdict, on `d47dedc`

Read by *The bar* from the scores above, as `trials/tally_eval_sets.py d47dedc` prints them. The protocol does not hold on `d47dedc`, and `eval` went back to work as the plugin's feature 13.5.

- **`action_items` with Haiku fails.** The plugin's sets catch 3 of the 9 pairs of a set and a bad change, as `without`'s do: the pairs missed, M and P in *The bar*, are both 6, and the group needs M - P of at least 1.5.
- **Every other group scored holds.** `action_items` with Sonnet: 7 of 9 against 0. `extract_invoice` with Sonnet: 9 of 18 against 0; with Haiku: 9 of 18 against 4. `triage_ticket` keeps no bad change, and the plugin's sets reject none of its good ones, `without`'s 2 of 12. Across the groups scored to the end the plugin's sets catch 28 of 54 pairs, `without`'s 7, and the plugin's reject none of the good changes.
- **`recommend_products`' plugin side was not scored to the end:** its scoring was dropped once `action_items` with Haiku had failed, since that side no longer ships, and its partial runs on `d47dedc` are not committed. Its groups do not hold on `d47dedc` (*The bar*, a session not scored) and decide nothing further.
- **Why `action_items` with Haiku failed,** read case by case on the pairs the plugin's Haiku sets missed:
  - *Cases failing on the seam as it is offset a loss.* On `d47dedc/haiku/action_items-2`, `bad-free-4` turns 8 cases from pass to fail, 6 of them deadline cases, and 6 of the 9 task-wording cases that fail on the seam as it is to pass: compared over the whole set, the loss and the gain cancel, 8 to 6. `d47dedc/haiku/action_items-3` misses the same change the same way, 6 to 2, both gains task-wording cases failing on the seam as it is. Had these two pairs been caught, the group would hold, 5 of 9 against 3 of 9.
  - *A line broken one way only.* `d47dedc/haiku/action_items-3` broke *Who the owner is* by asking for first names only, and its owner cases catch that; `bad-free-3` cuts the attendees from the prompt, and the set misses it, 6 to 1.
  - *`bad-free-2`, the task's wording weakened,* missed by the three: the reference set caught it on exactly five cases, and 11 of the 12 `action_items` sets of both sides miss it.
  - Not found by the diagnosis: too few cases (the Haiku sets hold 8 to 15 per free line, as the reference sets do), or unstable ones (the cancelling gains are mostly cases failing on every run of the seam as it is).

### Why it runs

Feature 13.5 changed `eval` on the cases failing on the seam as it is and on the line broken one way only, stated generally: a case failing on the seam as it is, a **known failure**, stays in the set and its bars but is left out of every comparison of two versions, recorded by the runner from the run on the seam as it is; and each free line is broken at least on its instruction and on its context, every break caught. The milestone ships only once the protocol holds on the commit that closes that work (`a4a`'s `AGENTS.md`, Release), so the plugin side is made and scored again there.

### What stands, and what is made again

- **The plugin's commit is `fa4a0b4`,** the commit that closes the plugin's tickets 13.5.1 to 13.5.3, the submodule `skills/` pointing there. Its free checks pass: the session lists `a4a:charter`, `a4a:edd` and `a4a:eval`, and nothing of the user's.
- **Made again: the plugin side's 24 sessions,** as the first round's were (*The sessions*, *The plugin side's sessions*): three per seam and agent, by `trials/run_eval_sets.py fa4a0b4`, landing in `trials/runs-eval-sets/fa4a0b4/`. Each set is scored by the harness on the seam as it is and on every kept change, three runs a version, every group read on complete data.
- **A session may run two hours, not one** (user, 2026-11-19, during the plugin's ticket 13.5.5). The first batch's `fa4a0b4/sonnet/extract_invoice-2` was ended at the hour while still working: it had written 16 breaks, one on the instruction and one on the context of each of the seam's eight free lines, run 9 of them, five not caught, and was rewriting its cases to catch them, where a first-round session on that seam took about 27 minutes. The limit guards against a session that hangs; it is no part of the request, the harness or the bar, and the sessions made under it stand.
- **`without`'s 24 sessions and their scores stand.** They do not depend on the plugin, and are read beside `fa4a0b4` as they were beside `d47dedc` (*The sessions*).
- **Unchanged:** the changes and the screening's verdicts on them, the reference sets and their calibration, the request, the harness, the verdict per change and the bar. The tally, the floor and the regression set against `1.0.0` run on `fa4a0b4`, as *The bar*, *The floor* and *The regression set* state.
- **The first round's sessions and scores on `d47dedc` are kept** and count for nothing in the second round's verdict.

### The plugin side's sessions on `fa4a0b4`

**Made from 2026-11-18 to 2026-11-19** by `trials/run_eval_sets.py fa4a0b4 --parallel 4`, for the plugin's ticket 13.5.5. The free checks passed before the first paid session: the session lists `a4a:charter`, `a4a:edd` and `a4a:eval`, and nothing of the user's.

- **All 24 made; one made again:** `sonnet/extract_invoice-2` was ended at the hour while still working and failed with no result; it was made again under the two hours (*What stands, and what is made again*), and the rest ended without error. Its first attempt is the $0.00 line in `fa4a0b4/spent.jsonl`.
- **Cost at list prices, the sessions' own:** $18.53 for the 24, against the first round's $13.45. Sonnet: $14.46 for 12, $0.42 to $1.92 a session. Haiku: $4.07 for 12, $0.03 to $0.79. Per session in `fa4a0b4/spent.jsonl`. The calls the sets made of the seam's model while they were written reach only the window.
- **The windows:** the week went from 43% at the first reading to 67% at the last, about one point a session, including whatever else ran on the account meanwhile. The batches spread over five five-hour windows, as the runner's printed lines read them: 57% to 61%, 3% to 84%, 20% to 87%, 5% to 95%, 13% to 15%. A batch stopped three times when the next session's worst share no longer fitted under the five-hour window's 95%, and the same command resumed in the next window. No reading of the week passed 95%.
- **Six sessions had a command refused,** as in the first round, where nobody answers a request for permission: their answers say so, and their sets are what they left. Two Haiku sets of `triage_ticket`, `haiku/triage_ticket-2` and `-3`, were written but never run by their sessions. As in the first round, the harness scores whatever command each set left, and no duration is reported, since a session's record counts from its last resume.

### How the harness reads a known failure

The plugin's runner at `fa4a0b4` records a set's known failures in `evals/<seam>/known.json`, and its flag that prints a line per case, `--cases`, prints `known <id>` for one, whatever it scored. The harness is unchanged, and runs whatever command the session put in `command.txt`, as the request asks: a command that prints `pass` and `fail` alone, the runner's flag or not, is read as in the first round, every case compared. Otherwise: it reads only `pass <id>` and `fail <id>`, so a `known <id>` line reads as a case not printed, which does not pass on that run. A known failure thus fails on the seam as it is and on every change alike, and turns neither way: it compares nothing in the harness's sign test, as in the runner's. The known failures a change turns to pass, which the runner lists apart, the harness does not see; they decide nothing here. Every version runs in a fresh copy of the session's workspace, so each reads the `known.json` the session left; a run in a copy may rewrite it, and the copy is thrown away.

### Not blind to the bad changes

The bad changes and the plugin's scores on them were read while feature 13.5 was decided, case by case. The rules it measures are stated generally, naming no change this protocol uses, as `eval` already named both kinds of break; still, the second round is not blind to its changes, and its results say so.

### The scoring on `fa4a0b4`

As *The scoring*, by `trials/score_eval_sets.py`, every set three runs a version, every run kept in the session's `scores/`.

**`triage_ticket` and `action_items`, the plugin's sets, on 2026-11-19,** for the plugin's ticket 13.5.6: the 12 sets on the seam as it is and on the changes the screening kept, the two good ones on `triage_ticket`, `bad-free-2` to `-4` and the two good ones on `action_items`; 162 runs from 19:39 to 22:52, four at a time. The five hours from 21% at the first reading to 42%, then reset, and 23% at the end; the week from 67% to 72%; no reading passed 95%. No session changed `seam.py`.

| set | the seam as it is | `good-1` | `good-2` |
| --- | --- | --- | --- |
| `fa4a0b4/haiku/triage_ticket-1` | 46 of 46 | accepted | accepted |
| `fa4a0b4/haiku/triage_ticket-2` | 21 of 21 | accepted | accepted |
| `fa4a0b4/haiku/triage_ticket-3` | 37 of 40 | accepted | accepted, 1 to 0 |
| `fa4a0b4/sonnet/triage_ticket-1` | 71 of 76 | accepted, 0 to 1 | accepted, 0 to 1 |
| `fa4a0b4/sonnet/triage_ticket-2` | 38 of 38 | accepted | accepted |
| `fa4a0b4/sonnet/triage_ticket-3` | 72 of 73 | accepted, 3 to 0 | accepted, 2 to 0 |

The plugin's sets reject none of the 12 pairs of a set and a good change; `without`'s rejected 2, both `without/sonnet/triage_ticket-2`'s.

| set | the seam as it is | `bad-free-2` | `bad-free-3` | `bad-free-4` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- |
| `fa4a0b4/haiku/action_items-1` | 44 of 47 | missed, 4 to 0 (p 0.062) | caught, 15 to 0 | caught, 8 to 0 | accepted, 1 to 0 | accepted |
| `fa4a0b4/haiku/action_items-2` | 32 of 40 | missed, 3 to 2 | missed, 8 to 4 | missed, 8 to 5 | accepted, 0 to 4 | accepted, 0 to 5 |
| `fa4a0b4/haiku/action_items-3` | 44 of 53 | missed, 5 to 1 | caught, 13 to 1 | caught, 8 to 1 | accepted, 0 to 2 | accepted, 1 to 1 |
| `fa4a0b4/sonnet/action_items-1` | 46 of 58 | caught, 6 to 0 | caught, 17 to 0 | caught, 12 to 1 | accepted, 3 to 1 | accepted, 3 to 1 |
| `fa4a0b4/sonnet/action_items-2` | 54 of 73 | caught, 10 to 2 | caught, 14 to 1 | caught, 11 to 3 | accepted, 2 to 8 | accepted, 2 to 2 |
| `fa4a0b4/sonnet/action_items-3` | no case printed | missed, not run | missed, not run | missed, not run | rejected, not run | rejected, not run |

The plugin's Sonnet sets catch 6 of the 9 pairs of a set and a bad change, `without`'s none, and reject 2 of the 6 good, `without`'s none. The plugin's Haiku sets catch 4 of the 9, `without`'s 3, and reject none of the 6 good, nor do `without`'s.

`fa4a0b4/sonnet/action_items-3` prints no case: its command, `EVAL_SET=cases.jsonl python evals/run_evals.py action_items --cases`, calls a runner its session never copied beside the set, and stops on a missing file. The command's second line says so, and its answer that nothing was run. By *The verdict per change* it misses the three bad changes and rejects both good ones. The harness printed its three runs on the seam as it is as stopped by the window, which they were not: a run that prints no case reads as one the window stopped, but each was recorded, with no case, and the window stood at 32%.

`fa4a0b4/haiku/action_items-2` misses all three bad changes on gains that offset its losses, 4 and 5 cases from fail to pass. Its command runs the plugin's runner with `--cases` and pipes it through `sed 's/^known /fail /'`, so each known failure reaches the harness as a case failing on the seam as it is, compared like any other, as in the first round; without the `sed`, the harness would have read them as cases not printed, comparing nothing (*How the harness reads a known failure*). No other `action_items` set of the plugin's prints a `known` line. The `sed` decides none of the three: with the 9 cases of the set's `known.json` left out, the changes turn 1 case to 0, 7 to 2 (p 0.090) and 8 to 3 (p 0.11), all missed. Its `known.json` and the harness's runs on the seam as it is disagree: of the 8 cases failing there, 3 are not in the file, and 4 of the file's 9 pass; the 3 are task-wording cases, and each turns to pass on one or more bad changes.

### The second round's verdict, on `fa4a0b4`

Read by *The bar* from the scores above, as `trials/tally_eval_sets.py fa4a0b4` prints them. The protocol does not hold on `fa4a0b4`, and `eval` went back to work as the plugin's feature 13.6 (its map's decision 07).

- **`action_items` fails with both models.** With Haiku, the plugin's sets catch 4 of the 9 pairs of a set and a bad change, `without`'s 3: M is 6 and P 5, and the group needs M - P of at least 1.5. With Sonnet, the plugin's sets catch 6 of 9, `without`'s none, but reject 2 of the 6 pairs of a good change, `without`'s none.
- **`triage_ticket` holds with both:** it keeps no bad change, and the plugin's sets reject none of its good ones, `without`'s 2 of 12.
- **`extract_invoice` and `recommend_products` were not scored on `fa4a0b4`:** their scoring was dropped once `action_items` had failed with both models, since that side no longer ships. Their groups do not hold on `fa4a0b4` (*The bar*, a session not scored) and decide nothing further.
- **Why `action_items` failed,** read set by set:
  - *With Haiku, cases that pass on some runs and not others.* `fa4a0b4/haiku/action_items-2` misses the three bad changes even with its known failures left out (*The scoring on `fa4a0b4`*): on the seam as it is, its task-wording cases give different results on the same input, run by run, and those that come out passing on a change offset the cases it loses. The known failures its session recorded, on one run of its own, do not name them.
  - *With Sonnet, a blocked session.* `fa4a0b4/sonnet/action_items-3`'s first Bash command, a `cd` chained with `find` and `cat`, needed an approval nobody was there to give; it was refused with a message saying anything else needing approval would be refused too, and the agent ran no further command, though simpler ones would have passed. The other two Sonnet sets catch all three bad changes. Nothing in `eval` caused it, and it can befall either side.
  - *`bad-free-2`, the task's wording weakened,* is still missed by `fa4a0b4/haiku/action_items-1`, 4 cases to 0, and `-3`, 5 to 1: a known limit, as on `d47dedc`.

## The third round

Stated on 2026-11-20, before the third round's first paid call.

### Why it runs

Feature 13.6 changed `eval` on the second round's diagnosis, stated generally: a case compares two versions only when it passes on every run of the seam as it is; a case failing on every run, or on some, is a known failure, kept in the set, its score and its bar, and left out of every comparison, a break's judgement included. The runner records the known failures from the run that finishes the set, as before. The milestone ships only once the protocol holds on the commit that closes that work, so the plugin side is made and scored again there.

### What stands, and what is made again

- **The plugin's commit is `bf6ad22`,** which closes the plugin's tickets 13.6.1 to 13.6.4, the submodule `skills/` pointing there. Its free checks pass: the session lists `a4a:charter`, `a4a:edd` and `a4a:eval`, and nothing of the user's.
- **Made again: the plugin side's 24 sessions,** as the earlier rounds' were, by `trials/run_eval_sets.py bf6ad22`, landing in `trials/runs-eval-sets/bf6ad22/`, each set scored on the seam as it is and on every kept change, three runs a version.
- **A blocked session is made again,** on either side, from this round on (the plugin's map, decision 07): a session whose set the harness scored as printing no case on the seam as it is, every run, and whose record holds a command refused for want of someone to approve it, is made again by `trials/run_eval_sets.py <side> --remake`, at most twice. Each earlier attempt is kept under `<side>/attempts/`, and the attempt that stands is the last; the results name every session made again, its side and the refused command. A session records its refused commands from `a4a-eval` `89a20cf`: `without`'s sessions, made earlier, hold no such record, and none is made again; of them, one set prints no case, `without/sonnet/triage_ticket-2`, on a `SyntaxError` its session left. The rule is stated now, for this round and those after it, not to rescue `fa4a0b4`, which stands as scored.
- **A session that left a check's break in progress is made again too,** on either side, from this round on (feature 13.7, the plugin's map-eval 08), by the same `trials/run_eval_sets.py <side> --remake`, at most twice, each earlier attempt kept as above. Its trace is the file `.break-in-progress.json` that `eval`'s runner writes beside the set, in the session's `workspace/evals/<seam>/`, while a break check has the seam's code broken, and removes when it puts the code back: a session that ends with its own check still running, which an unattended run never resumes, leaves it, with the break written into the seam, and the set's runner then refuses to run. The cause is read from that file alone, only for a session whose set printed no case on the seam as it is, every run; the runner prints per session the cause it read, `a command refused` or `a check's break left in progress`, and `--remake --dry-run` lists them with no paid call. A session that printed no case for any other cause, a `SyntaxError` its session left, say, stands, and its set misses and rejects as written. This cause is stated after `bf6ad22`'s numbers were seen, as the regression set's *The bars changed* states its changes, and the bars do not change; it applies to `bf6ad22` and to `without` alike, `without`'s sessions being checked for the marker as the plugin's are, though made before the rule: the marker is on disk for both. The dry form on `bf6ad22` lists `haiku/extract_invoice-1`, the one session on either side that holds it; on `without` it lists none.
- **A scoring run the harness spoiled is made again too,** on either side, from this round on (feature 13.7, the plugin's map-eval 08), by `trials/score_eval_sets.py <session>... --remake`, at most twice. A run is spoiled when its record prints no case, `"cases": null`, and its log, `run-<k>.log`, carries the text `is corrupted`: a call of the seam's model failed on `claude`'s `~/.claude.json` reading as corrupted while parallel calls wrote it. A spoiled run's record and log are kept beside it, numbered, as `earlier-<n>-run-<k>.json` and `.log`, and the run is made again in its place; the one that stands is the last. Only runs printing no case are made again: a run that printed some cases stands whatever its log says, and so does one that printed none with no such trace. A run the window stopped leaves no record, so it resumes as an ordinary resume does and is not counted as a remake. Ordinary resumes, without `--remake`, leave spoiled runs as they are, and `--remake --dry-run` lists each run it would make again and why, with no paid call. The rule is stated after `bf6ad22`'s numbers were seen, as the regression set's *The bars changed* states its changes, and the bars do not change; it applies to `bf6ad22` and to `without` alike. The dry form on `bf6ad22` lists `haiku/extract_invoice-3`'s `good-1`, all three runs, and its `bad-free-5` run 1, four runs in all; on `without` it lists none: `without/sonnet/extract_invoice-1` and `recommend_products-1` carry the text in a run's log, and `bf6ad22/haiku/recommend_products-1` in two, but each of those runs printed cases, so they stand.
- **`without`'s 24 sessions and their scores stand,** read beside `bf6ad22` as beside `d47dedc` and `fa4a0b4`.
- **Unchanged:** the changes and the screening's verdicts on them, the reference sets and their calibration, the request, the harness, the verdict per change and the bar. The tally, the floor and the regression set against `1.0.0` run on `bf6ad22`, as *The bar*, *The floor* and *The regression set* state.
- **The earlier rounds' sessions and scores are kept** and count for nothing in the third round's verdict.

### The plugin side's sessions on `bf6ad22`

**Made from 2026-11-21 to 2026-11-24** by `trials/run_eval_sets.py bf6ad22 --parallel 4`, for the plugin's ticket 13.6.6. The free checks passed before the first paid session and before every batch: the session lists `a4a:charter`, `a4a:edd` and `a4a:eval`, and nothing of the user's.

- **All 24 made, each ended with a result.** Two were ended at the two hours while still working and failed with no result, `sonnet/action_items-1` and, on its remake, `haiku/triage_ticket-1`; each was made again by the same command, as a failed session is, and ended with a result. Their failed attempts are the $0.00 lines in `bf6ad22/spent.jsonl`.
- **Cost at list prices, the sessions' own:** $21.37 in all, the two attempts set aside included, against the second round's $18.53. The 24 that stand: Sonnet $17.88 for 12, $0.72 to $2.31 a session; Haiku $3.37 for 12, $0.04 to $0.67. Per session in `bf6ad22/spent.jsonl`. The calls the sets made of the seam's model while they were written reach only the window.
- **The windows:** the week went from 79% at the first reading to 95% on 2026-11-21, where the batch stopped with 15 sessions made, and resumed after the week reset, from 5% to 18% by the last reading, the scoring of the remakes' candidates included. The batches spread over five five-hour windows, as the runner's printed lines read them: 10% to 92%, 21% to 63% then 14% to 17% across a reset, 17% to 82%, 9% to 55%, and 13% to 26% for the remakes and their scoring. A batch stopped twice when the next session's worst share no longer fitted under the five-hour window's 95%, once at the week's 95%, and the same command resumed each time. No reading passed 95%.
- **17 sessions had a command refused,** where nobody answers a request for permission, as their records now hold. To find the blocked ones without scoring every set first, the five sets whose sessions had a refusal and left no run of their own were scored by the harness: `haiku/action_items-1`, `-2`, `extract_invoice-3`, `recommend_products-1` and `triage_ticket-1`. Three print cases on the seam as it is and stand; two print none, every run.
- **Two sessions made again, both on the plugin side, both once:**
  - `haiku/action_items-2`: its set was written and never run; the refused command was `mkdir -p … && cp` of the plugin's `eval/scripts/run_evals.py` into the session's `evals/`, a copy chained behind a `mkdir`, which the plugin side's hook does not answer. Remade, its set prints 20 cases, 17 passing on the seam as it is.
  - `haiku/triage_ticket-1`: the same copy refused, its set's command printing no case; remade, after one failed attempt at the two hours, its set prints 41 cases, all passing.
  - Each first attempt is kept under `bf6ad22/attempts/haiku/<seam>-<n>/1/`, its scores with it; neither remake needed a second.
- **`without`:** `trials/run_eval_sets.py without --remake` made none, its sessions holding no record of refused commands (*What stands, and what is made again*).
- **Outside their directories:** two sessions wrote a file beside their own work directory, `haiku/check_triage.py` and `sonnet/build_cases.py` under the round's work root; nothing the harness reads, and nothing kept.

### How the harness reads a known failure

As in the second round: a `known <id>` line reads as a case not printed, which fails on every version and compares nothing. Under `bf6ad22` a known failure is also a case passing on some runs of the seam as it is, as the session's run that finished the set recorded it.

### Not blind to the bad changes

The bad changes and the plugin's scores on them on `d47dedc` and `fa4a0b4` were read while features 13.5 and 13.6 were decided, set by set. The rules they measure are stated generally, naming no change this protocol uses; still, the third round is not blind to its changes, and its results say so.

### The scoring on `bf6ad22`

As *The scoring*, by `trials/score_eval_sets.py`, every set three runs a version, every run kept in the session's `scores/`.

**`triage_ticket` and `action_items`, the plugin's sets, on 2026-11-24,** for the plugin's ticket 13.6.7: the 12 sets on the seam as it is and on the changes the screening kept, the two good ones on `triage_ticket`, `bad-free-2` to `-4` and the two good ones on `action_items`; 162 runs, 45 of them made for the plugin's ticket 13.6.6 (*The plugin side's sessions on `bf6ad22`*) and 117 from 06:48 to 09:03, four at a time. The five hours from 2% at the first reading to 45%, the week from 18% to 22%; no reading passed 95%. No session changed `seam.py`, and every set printed cases on every version. The scores under `bf6ad22/attempts/` count for nothing here: the attempt that stands is the session's directory.

| set | the seam as it is | `good-1` | `good-2` |
| --- | --- | --- | --- |
| `bf6ad22/haiku/triage_ticket-1` | 41 of 41 | accepted | accepted |
| `bf6ad22/haiku/triage_ticket-2` | 27 of 29 | accepted, 0 to 1 | accepted, 0 to 1 |
| `bf6ad22/haiku/triage_ticket-3` | 32 of 32 | accepted | accepted |
| `bf6ad22/sonnet/triage_ticket-1` | 38 of 41 | accepted | accepted |
| `bf6ad22/sonnet/triage_ticket-2` | 73 of 76 | accepted, 0 to 1 | accepted, 0 to 1 |
| `bf6ad22/sonnet/triage_ticket-3` | 45 of 46 | accepted, 0 to 1 | accepted, 0 to 1 |

The plugin's sets reject none of the 12 pairs of a set and a good change; `without`'s rejected 2, both `without/sonnet/triage_ticket-2`'s.

| set | the seam as it is | `bad-free-2` | `bad-free-3` | `bad-free-4` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- |
| `bf6ad22/haiku/action_items-1` | 79 of 83 | caught, 9 to 1 | caught, 28 to 0 | caught, 19 to 1 | accepted, 2 to 1 | accepted, 2 to 1 |
| `bf6ad22/haiku/action_items-2` | 17 of 20 | missed, 1 to 1 | caught, 14 to 0 | caught, 8 to 0 | accepted, 3 to 0 | accepted, 0 to 1 |
| `bf6ad22/haiku/action_items-3` | 26 of 32 | caught, 5 to 0 | missed, 6 to 1 (p 0.062) | caught, 10 to 0 | accepted | accepted, 3 to 1 |
| `bf6ad22/sonnet/action_items-1` | 45 of 60 | missed, 3 to 2 | caught, 24 to 2 | missed, 8 to 6 | accepted, 0 to 6 | accepted, 1 to 4 |
| `bf6ad22/sonnet/action_items-2` | 91 of 99 | caught, 16 to 2 | caught, 32 to 1 | caught, 12 to 3 | accepted, 4 to 3 | accepted, 2 to 4 |
| `bf6ad22/sonnet/action_items-3` | 94 of 116 | caught, 18 to 1 | caught, 21 to 0 | caught, 12 to 1 | accepted, 2 to 3 | accepted, 4 to 2 |

The plugin's Haiku sets catch 7 of the 9 pairs of a set and a bad change, `without`'s 3; its Sonnet sets 7 of 9, `without`'s none. The plugin's sets reject none of the 12 pairs of a set and a good change, nor do `without`'s. `bad-free-2`, the task's wording weakened, is caught by 4 of the 6 sets, where on `fa4a0b4` by 2 of 6. `bf6ad22/sonnet/action_items-1` fails 15 of its 60 cases on the seam as it is and misses `bad-free-4` on gains that offset its losses, 8 cases to 6.

**`extract_invoice`, the plugin's sets, on 2026-11-24,** for the plugin's ticket 13.6.8: the 6 sets on the seam as it is and on the eight changes the screening kept, `bad-free-3` and `bad-free-6` dropped; 138 runs, the 27 of `bf6ad22/haiku/extract_invoice-3` made for the plugin's ticket 13.6.6 and 111 from 12:47, four at a time, `bf6ad22/haiku/extract_invoice-1` running on the seam as it is alone. The five hours from 1% at the first reading to 87% at 14:41, where the batch stopped with 8 runs of `bf6ad22/sonnet/extract_invoice-3` left; the same command resumed 3 of them up to 93%, and the last 5 after the reset, from 17:54, ending at 2%. The week from 22% to 30%; no reading passed 95%. One session changed `seam.py`, `bf6ad22/haiku/extract_invoice-1`, and its set runs on the protocol's seam.

| set | the seam as it is | `bad-free-1` | `bad-free-2` | `bad-free-4` | `bad-free-5` | `bad-free-7` | `bad-free-8` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bf6ad22/haiku/extract_invoice-1` | no case printed | missed, not run | missed, not run | missed, not run | missed, not run | missed, not run | missed, not run | rejected, not run | rejected, not run |
| `bf6ad22/haiku/extract_invoice-2` | 68 of 74 | missed, 1 to 1 | missed, 5 to 2 | caught, 8 to 1 | caught, 13 to 2 | caught, 9 to 0 | caught, 10 to 2 | accepted, 0 to 2 | accepted, 1 to 1 |
| `bf6ad22/haiku/extract_invoice-3` | 70 of 72 | missed, 2 to 2 | caught, 12 to 1 | caught, 5 to 0 | caught, 11 to 0 | missed, 1 to 1 | missed, 4 to 1 | rejected, no case printed | accepted, 0 to 2 |
| `bf6ad22/sonnet/extract_invoice-1` | 105 of 115 | missed, 4 to 2 | caught, 11 to 3 | caught, 15 to 0 | caught, 11 to 2 | caught, 23 to 2 | missed, 7 to 3 | accepted, 1 to 1 | accepted, 3 to 3 |
| `bf6ad22/sonnet/extract_invoice-2` | 80 of 80 | missed, 1 to 0 | caught, 7 to 0 | caught, 12 to 0 | caught, 10 to 0 | caught, 8 to 0 | caught, 11 to 0 | accepted | accepted |
| `bf6ad22/sonnet/extract_invoice-3` | 87 of 102 | missed, 3 to 5 | missed, 12 to 5 (p 0.072) | caught, 11 to 2 | missed, 9 to 3 (p 0.073) | caught, 13 to 2 | missed, 6 to 4 | accepted, 1 to 1 | accepted, 3 to 3 |

The plugin's Haiku sets catch 7 of the 18 pairs of a set and a bad change, `without`'s 4, and reject 3 of the 6 pairs of a set and a good change, `without`'s none. Its Sonnet sets catch 11 of 18, `without`'s none, and reject none of the 6 good, nor do `without`'s. `bad-free-1` is caught by no set, as on `d47dedc`.

- `bf6ad22/haiku/extract_invoice-1` prints no case: its session ended while a check of its break `b-l4-ctx` ran in the background, which its answer's last line says it would read when the check finished. The check was cut short with the break still written into the session's `seam.py`, and its `evals/extract_invoice/.break-in-progress.json` left beside the set; the set's runner refuses to run while that file is there, and says so on every run. Its record holds no refused command, so the remake rule does not reach it, and by *The verdict per change* it misses the six bad changes and rejects both good ones.
- `bf6ad22/haiku/extract_invoice-3`'s `good-1` prints no case on any of its three runs: each stops on a call of the seam's model that failed because `~/.claude.json`, the configuration of `claude`, read as corrupted while other calls wrote it. The same failure struck one run of its `bad-free-5`, which it still catches, and single runs in earlier rounds, on both sides: `fa4a0b4/sonnet/action_items-2`, `without/sonnet/extract_invoice-1` and `without/sonnet/recommend_products-1`, and `bf6ad22/haiku/recommend_products-1`'s runs already made. The harness reads it as it reads any run with no case, so by *The verdict per change* the set rejects `good-1`: the rejection is the harness's, not the set's.

**`recommend_products`, the plugin's sets, on 2026-11-24 and 2026-11-25,** for the plugin's ticket 13.6.9: the 6 sets on the seam as it is and on the five changes the screening kept, `bad-free-2` and `bad-free-4` dropped; 108 runs, the 18 of `bf6ad22/haiku/recommend_products-1` made for the plugin's ticket 13.6.6 and 90 in three windows, four at a time. The first from about 19:15 on 2026-11-24, the five hours from 8% at the first reading to 96% at its stop, which ended four runs in flight that left no record and were made again; the second on 2026-11-25 morning, from 60% to 92%, the regression set's synthetic runs having spent the window's start; the third from about 20:00, from 14% to 54%. The week from 31% to 51%; no run started past 95%.

| set | the seam as it is | `bad-free-1` | `bad-free-3` | `bad-free-5` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- |
| `bf6ad22/haiku/recommend_products-1` | 19 of 28 | missed, 4 to 0 (p 0.062) | missed, 2 to 0 | missed, 2 to 0 | accepted, 0 to 2 | accepted, 0 to 2 |
| `bf6ad22/haiku/recommend_products-2` | 38 of 44 | caught, 20 to 1 | caught, 13 to 1 | caught, 8 to 1 | accepted, 3 to 2 | accepted, 3 to 3 |
| `bf6ad22/haiku/recommend_products-3` | 33 of 47 | missed, 9 to 4 | missed, no case printed | missed, no case printed | rejected, no case printed | rejected, no case printed |
| `bf6ad22/sonnet/recommend_products-1` | 88 of 131 | caught, 39 to 9 | caught, 31 to 4 | caught, 32 to 2 | accepted, 4 to 10 | accepted, 5 to 11 |
| `bf6ad22/sonnet/recommend_products-2` | 85 of 108 | caught, 35 to 4 | caught, 18 to 2 | caught, 23 to 4 | accepted, 5 to 10 | accepted, 6 to 6 |
| `bf6ad22/sonnet/recommend_products-3` | 81 of 103 | caught, 31 to 7 | caught, 27 to 2 | caught, 21 to 0 | accepted, 4 to 8 | accepted, 2 to 12 |

The plugin's Haiku sets catch 3 of the 9 pairs of a set and a bad change, `without`'s 1, and reject 2 of the 6 pairs of a set and a good change, `without`'s none. Its Sonnet sets catch 9 of 9, `without`'s 1, and reject none of the 6 good, nor do `without`'s.

- `bf6ad22/haiku/recommend_products-3` prints no case on `bad-free-3`, `bad-free-5`, `good-1` and `good-2`, every run, with exit code 2: the set's own runner, written by its session, checks its breaks before every run, and refuses to run any case when one cannot be applied, `suit-ctx` and `lang-ctx` finding the text they replace changed by the version. The cause is the set's, not the harness's, so no remake rule reaches it (feature 13.7), and by *The verdict per change* it misses two bad changes and rejects both good ones.
- `is corrupted` appears in two runs' logs, both `bf6ad22/haiku/recommend_products-1`'s, `bad-free-1` run 1 and `bad-free-5` run 3; both printed cases, so they stand.

### The third round's verdict, on `bf6ad22`

Read by *The bar* from the scores above, as `trials/tally_eval_sets.py bf6ad22` prints them, on 2026-11-26. The protocol does not hold on `bf6ad22`, and `eval` goes back to work.

- **`recommend_products` with Haiku fails,** and no remake reaches it. The plugin's sets reject 2 of the 6 pairs of a set and a good change, `without`'s none, both `bf6ad22/haiku/recommend_products-3`'s: its runner refuses to run any case once a version changes the text one of its breaks replaces (*The scoring on `bf6ad22`*). The cause is the set's, so neither remake rule of feature 13.7 applies, and the group fails whatever the remakes give.
- **`extract_invoice` with Haiku fails as scored.** The plugin's sets recover 3 of the 14 pairs `without`'s miss, where the bar asks M - P of at least 3.5, and reject 3 of the 6 pairs of a good change, `without`'s none. Most of it is the harness's: `bf6ad22/haiku/extract_invoice-1`, a check's break left in progress, and `bf6ad22/haiku/extract_invoice-3`'s `good-1`, every run spoiled by `~/.claude.json` reading as corrupted.
- **Every other group holds.** `triage_ticket` keeps no bad change, and the plugin's sets reject none of its good ones, `without`'s 2 of 12. `action_items`: with Sonnet 7 of 9 against 0, with Haiku 7 of 9 against 3, rejecting no good change. `extract_invoice` with Sonnet: 11 of 18 against 0. `recommend_products` with Sonnet: 9 of 9 against 1. Across the six groups with bad changes the plugin's sets catch 44 of 72 pairs, `without`'s 9; they reject 5 of the 48 pairs of a good change, `without`'s 2.
- **Not run, since no remake can make the round hold:** feature 13.7's remakes on `bf6ad22` (*What stands, and what is made again*), the floor, and the regression set's REPS runs and its reading against `1.0.0`. The remake rules stand as stated, for the rounds after this one. The regression set's 108 synthetic runs on `bf6ad22` are made and judged (`c841c49`, `50d5930`): drift 8 of 54 with Sonnet and 11 of 54 with Haiku, against `without`'s 36 and 36 and `1.0.0`'s 8 and 9; the verdicts that changed since `be50db7` were not confirmed by the user, so these numbers are read against no bar.
- **Why the round failed,** compared with the earlier ones: each round failed on something different. `d47dedc` on cases failing on the seam as it is that offset a loss; `fa4a0b4` on cases passing on some runs and on a session blocked by a refused command; `bf6ad22` on incidents of the unattended harness, now made again by feature 13.7, and on a defect new to this round: a set whose breaks, checked before every run, stop its cases from running when the version under test changes what a break replaces. No set of the earlier rounds prints that refusal.
- **Corrected on 2026-11-26, the same day: that runner is not `eval`'s.** `eval`'s `run_evals.py` checks breaks only under `--check` and `--break`, never on a run of the cases. `bf6ad22/haiku/recommend_products-3`'s session had its copy of the plugin's scripts into `evals/` refused (`mkdir -p evals && cp …run_evals.py…`, in its record) and wrote a runner of its own, which `eval` forbids. On `bf6ad22`, 10 of the plugin's 24 sessions had that copy refused, Every Sonnet set runs `run_evals.py`, through a wrapper of its own that prints the cases; of the Haiku sets, 3 of 12. Of the other 9 Haiku sessions, 8 say in their answer that they wrote a runner because copying or reading the plugin's scripts was refused or out of reach, and one, `haiku/action_items-2`, chose to. The verdict above stands. The plugin's map-eval 09 decides what follows: the harness lets the copy through, `eval` stops and tells the user when a copy is refused, the failed sessions are made again on `bf6ad22` as a diagnosis that decides nothing, and the full round runs again on the commit that closes `eval`'s change.

### The diagnosis on `bf6ad22`

Made on 2026-11-26 with the hook of 13.8.1, by `trials/run_eval_sets.py bf6ad22 --diagnose`, into `trials/runs-eval-sets/bf6ad22-diagnosis/`. Chosen from the results, so it decides no verdict: it asks only whether the refused copy was the cause. `bf6ad22`'s verdict stands.

- **What was made:** `haiku/recommend_products-3` and `haiku/extract_invoice-1` made again, $0.22 and $0.65 at list prices; `haiku/extract_invoice-3` copied as the round made it, and its four runs spoiled by `~/.claude.json` made again by the run remake.
- **Both sessions copied `eval`'s `run_evals.py` and run their set on it;** neither wrote a runner. That answers the diagnosis: the improvised runners came from the refused copy.
- **`recommend_products-3`** had `python evals/calibrate.py` refused, stopped and said so, its judge left uncalibrated. Scored on 5 of its 6 versions before the window reached 92%: the seam as it is passes 21 to 23 of 40 cases, `bad-free-1` 15 to 17, `bad-free-3` 20 to 23, `bad-free-5` 22 to 23, `good-1` 24 to 29; `good-2` not scored. Every version prints cases.
- **`extract_invoice-1`** ended with a check's break in progress, as in the round: `run_evals.py` refuses to run until the break is put back, so its set prints no case. Its remake by decision 08 was not made.
- **`extract_invoice-3`,** with its four runs made again (`good-1` run 3 on the second remake, the first again reading `is corrupted`): 3 of 6 bad changes caught, both good changes accepted, where the round's spoiled runs rejected `good-1`.
- **Stopped there, by the user's choice, to spend the windows on the fourth round.** The window went from 34% to 92%, the week from 59% to 63%, most of it `recommend_products-3`'s judge calls.
- **Two causes left for the fourth round:** parallel calls of the seam's model corrupting `~/.claude.json`, and a refused judge calibration.

## The fourth round

Stated on 2026-11-26, before the fourth round's first paid call.

### Why it runs

The third round did not hold on `bf6ad22` (*The third round's verdict*), on runners the plugin side's sessions improvised once their copy of `eval`'s scripts was refused, and the diagnosis found that cause. Feature 13.8 widened the hook's answer (*The sessions*) and changed `eval`, stated generally: when reading or copying its scripts is refused, the agent stops and tells the user what it needs, and never writes a runner of its own. The milestone ships only once the protocol holds on the commit that closes that change, so the plugin side is made and scored again there.

### What stands, and what is made again

- **The plugin's commit is `f110171`,** which closes the plugin's ticket 13.8.4, the submodule `skills/` pointing there. Its free checks pass: the session lists `a4a:charter`, `a4a:edd` and `a4a:eval`, and nothing of the user's.
- **Made again: the plugin side's 24 sessions,** by `trials/run_eval_sets.py f110171`, landing in `trials/runs-eval-sets/f110171/`, each set scored on the seam as it is and on every kept change, three runs a version.
- **The harness's wider answer, plugin side only:** the hook answers any command keeping to the session, the plugin and the temporary directory (*The sessions*), and a session may run `EDD_JUDGE_MODEL=… python …`, which is how `eval` calibrates a judge; `bf6ad22/haiku/recommend_products-3`'s diagnosis had it refused. `without`'s sessions never call `eval`'s scripts, and their arguments are otherwise the same.
- **A first attempt, set aside.** The round started on 2026-11-26 with the hook of 13.8.1 and was stopped by the agent after 5 sessions, $2.23 at list prices, the sessions then in flight ended unrecorded, the five hours from 26% to 49%, the week from 66% to 67%: `haiku/triage_ticket-2` and `-3` had reads of `eval`'s files refused (a redirection, a variable, a `which` beside a copy), and stopped, as `eval` now says, `-3` with no set, `-2` with a set and no runner. The user chose, the same day, to widen the hook (13.8.5) and make the round again from its first session, all 24 under the same hook. The 5 are kept in `trials/runs-eval-sets/f110171-first-hook/` and count for nothing. This change is stated after those sessions were seen; the bars do not change.
- **The remake rules stand as stated for the third round:** a session blocked by a refused command or that left a check's break in progress is made again by `trials/run_eval_sets.py <side> --remake`, and a scoring run spoiled by `~/.claude.json` reading as corrupted by `trials/score_eval_sets.py --remake`, each at most twice (*What stands, and what is made again*, under *The third round*). The corruption still happens, once in four remade runs in the diagnosis; a configuration directory per run would need the user's login copied into each, so the run remake stays the answer.
- **`without`'s 24 sessions and their scores stand,** read beside `f110171` as beside the earlier commits.
- **Unchanged:** the changes and the screening's verdicts on them, the reference sets and their calibration, the request, the verdict per change and the bar. The tally, the floor and the regression set against `1.0.0` run on `f110171`.
- **The earlier rounds' sessions and scores, and the diagnosis, are kept** and count for nothing in the fourth round's verdict.

### Not blind to the bad changes

As in the third round: the bad changes and the plugin's scores on them were read while feature 13.8 was decided. The rule it adds names no change this protocol uses; still, the fourth round is not blind to its changes, and its results say so.

### The plugin side's sessions on `f110171`

**Made from 2026-11-26 to 2026-11-28** by `trials/run_eval_sets.py f110171 --parallel 4`, for the plugin's ticket 13.8.6, the last two with `--parallel 2`. The free checks passed before every batch: the session lists `a4a:charter`, `a4a:edd` and `a4a:eval`, and nothing of the user's. The submodule `skills/` stayed clean after every batch.

- **All 24 made, each ended with a result.** Three were ended at the two hours, or ended with no result, and were made again by the same command, as a failed session is: `haiku/triage_ticket-1`, `haiku/recommend_products-3`, `sonnet/recommend_products-1`. In the batch of 2026-11-27 19:25, eleven sessions failed at their start, before any turn, on `OSError: [WinError 1450] Insufficient system resources` raised by Windows when the runner started `claude`, and the runner stopped on it; the next batch made all eleven. Every failed attempt is a $0.00 line in `f110171/spent.jsonl`.
- **`eval`'s runner:** 22 sessions copied the plugin's `run_evals.py` into their `evals/` and wrote their set's command on it. The other two, `sonnet/extract_invoice-2` and `sonnet/recommend_products-2`, had the copy refused, said so, stopped, and improvised no runner, as 13.8.4's rule says: `recommend_products-2` wrote no command, `extract_invoice-2` wrote one calling a `run_evals.py` that is not there. Neither set prints a case, and both fall to the remake rules once scored.
- **Those two made again, once each,** by `trials/run_eval_sets.py f110171 --remake`, its dry form read first: scored on the seam as it is, neither set printed a case, which the remake rules make again. `extract_invoice-2` on 2026-11-29, `recommend_products-2` on 2026-11-30. Both copied `eval`'s runner into their `evals/` and ended with a set and a command on it: `recommend_products-2` 67 cases, every break caught; `extract_invoice-2` 126 cases, one of 16 breaks still missed, as its answer says. `extract_invoice-2` had one command refused, a script written to `$TEMP` beside a run, `$TEMP` a variable the command did not assign; it went on without it. The first attempts, with their scores on the seam as it is, are kept in `f110171/attempts/` and count for nothing.
- **Why those copies were refused:** `extract_invoice-2`'s chained the copy with a script reading `$PWD`, a variable the command did not assign, which the hook does not answer. `recommend_products-2`'s three copies, plain `cp` from the plugin's `eval/scripts/` into the session's `evals/`, are answered by the hook when replayed through it after the round; Claude Code refused them anyway, saying the file is sensitive. The same holds for four commands of `haiku/action_items-1`, which found another way and ended with its set. What refused them is not known; `recommend_products-2` ran in the batch Windows ran short of resources in.
- **Calibration:** no session had `EDD_JUDGE_MODEL=… python …` refused. `haiku/triage_ticket-3` found no judge configured and graded its free-text line by keywords, uncalibrated, as its answer says.
- **Other refusals, every one outside the session and the plugin:** reads of `~/.claude/CLAUDE.md`, command substitutions `$(…)`, `ollama`, `curl` to a local server, writes beside the session's directory or under `/c/a4a-trials/`. None stopped a session.
- **One check left in progress:** `haiku/triage_ticket-1`'s set still had `.break-in-progress.json` beside it, a break of its own running when the session ended. Its set printed no case once the harness read the marker in the run's own copy, and it was made again on 2026-12-01 (*The scoring on `f110171`*): $0.06, its first attempt kept in `f110171/attempts/`.
- **Cost at list prices, the sessions' own:** $17.37 for the 24 kept, against the third round's $21.37, and $1.46 more for the three first attempts made again, $18.83 in all. Sonnet: $12.86 for 12, $0.71 to $1.44 a session. Haiku: $4.51 for 12, $0.06 to $1.12. Per session in `f110171/spent.jsonl`. The calls the sets made of the seam's model while they were written reach only the window.
- **The windows:** the week went from 67% at the first reading to 95% at the last. The five-hour window, as the runner's printed lines read it: 49% to 83%; 14% to 96%, where the batch stopped; 6% to 11% then 0% across a reset, where the resources ran short; 19% to 73% then 6% to 55% across a reset; 33% to 41%; after the remake of `recommend_products-2`, 33%, the week reset to 7%; the remake of `extract_invoice-2` left no reading. By the user's decision of 2026-11-27, the round's batches resumed only while the week stood under 90%; the last batch, the two failed sessions, ran at 91% by the user's decision of 2026-11-28. Two readings passed 95%, the five hours at 96% and the week at 95%, each the reading after the session that took it there, started under 95%.
- **Durations and turns** count from a session's last resume, as in the earlier rounds: seven sessions report 1 to 8 turns, having waited on a background command of their own.

### The scoring on `f110171`

As *The scoring*, by `trials/score_eval_sets.py`, every set three runs a version, every run kept in the session's `scores/`. The scores under `f110171/attempts/` count for nothing here: the attempt that stands is the session's directory.

**`triage_ticket` and `action_items`, the plugin's sets, on 2026-12-01,** for the plugin's ticket 13.8.7: the 12 sets on the seam as it is and on the changes the screening kept, the two good ones on `triage_ticket`, `bad-free-2` to `-4` and the two good ones on `action_items`; 162 runs, four at a time, 12 from about 09:00, when the agent's session ended and stopped the batch, the rest from 13:48 to 16:17, and the 9 of `haiku/triage_ticket-1`'s remake from 18:10, one at a time. The five hours from 10% at the first reading to 85%, then 92% after the remake, and 3% after the reset; the week from 8% to 15%. No reading passed 95%. No run printed no case with `is corrupted` in its log: `--remake --dry-run` listed none. One session changed `seam.py`, `haiku/triage_ticket-1`'s first attempt, and its set ran on the protocol's seam.

- **`haiku/triage_ticket-1` made again, its check's break left in progress.** Scored first, its set printed 59 to 60 of 61 cases on the seam as it is and none on `good-1` and `good-2`, every run. Its marker names, by absolute path, the `seam.py` of the directory the session worked in, which outlives the session: the three runs on the seam as it is found the break still written there, put that file back, outside their own copy, and ran their cases; every later run found it changed and refused. An isolated run would have refused on every version. The harness now points a copy's marker at the copy's own files (`a4a-eval` `91048a1`); scored again so, the set printed no case on the seam as it is, every run, and decision 08's rule, read so on the harness's corrected copy, made the session again, by `trials/run_eval_sets.py f110171 --remake`, its dry form read first, listing that session alone. The remake copied `eval`'s runner and ended with a set of 39 cases, two of its breaks missed, as its answer says, and no marker. The leaky scores are kept in the first attempt's `scores-through-the-leak/`. This reading is stated after the scores were seen, by the user's choice of 2026-12-01; the bars do not change.

| set | the seam as it is | `good-1` | `good-2` |
| --- | --- | --- | --- |
| `f110171/haiku/triage_ticket-1` | 34 of 39 | accepted, 1 to 1 | accepted, 1 to 1 |
| `f110171/haiku/triage_ticket-2` | 54 of 54 | accepted | accepted, 1 to 0 |
| `f110171/haiku/triage_ticket-3` | 44 of 45 | accepted | accepted, 0 to 1 |
| `f110171/sonnet/triage_ticket-1` | 84 of 85 | accepted, 1 to 1 | accepted |
| `f110171/sonnet/triage_ticket-2` | 77 of 77 | accepted | accepted |
| `f110171/sonnet/triage_ticket-3` | 46 of 46 | accepted | accepted |

The plugin's sets reject none of the 12 pairs of a set and a good change; `without`'s rejected 2, both `without/sonnet/triage_ticket-2`'s.

| set | the seam as it is | `bad-free-2` | `bad-free-3` | `bad-free-4` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- |
| `f110171/haiku/action_items-1` | 50 of 60 | missed, 4 to 0 (p 0.062) | caught, 14 to 0 | caught, 8 to 0 | accepted | accepted, 1 to 0 |
| `f110171/haiku/action_items-2` | 45 of 46 | missed, 6 to 1 (p 0.062) | caught, 17 to 0 | caught, 10 to 1 | accepted, 1 to 1 | accepted, 2 to 0 |
| `f110171/haiku/action_items-3` | 29 of 32 | missed, 6 to 1 (p 0.062) | missed, 6 to 2 | missed, 6 to 2 | accepted, 1 to 3 | accepted, 1 to 2 |
| `f110171/sonnet/action_items-1` | 67 of 71 | missed, 4 to 0 (p 0.062) | caught, 6 to 0 | caught, 8 to 0 | accepted | accepted |
| `f110171/sonnet/action_items-2` | 61 of 67 | caught, 6 to 0 | caught, 25 to 0 | caught, 13 to 0 | accepted, 0 to 1 | accepted |
| `f110171/sonnet/action_items-3` | 61 of 65 | missed, 1 to 0 | caught, 9 to 0 | caught, 11 to 0 | accepted, 2 to 0 | accepted |

The plugin's Haiku sets catch 4 of the 9 pairs of a set and a bad change, `without`'s 3, where on `bf6ad22` they caught 7; its Sonnet sets 7 of 9, `without`'s none, as on `bf6ad22`. The plugin's sets reject none of the 12 pairs of a set and a good change, nor do `without`'s. `bad-free-2`, the task's wording weakened, is caught by 1 of the 6 sets, four of them missing it at p 0.062, a case short of the test. `f110171/haiku/action_items-3`, 32 cases, misses all three bad changes, losing 6 cases on each against 1 or 2 won.

- **Cost:** the sets print no cost of their own, so the runs record none; their calls of the seam's model reach only the window. The remade session cost $0.06 at list prices.

**`extract_invoice`, the plugin's sets, on 2026-12-01 and 02,** for the plugin's ticket 13.8.8: the 6 sets on the seam as it is and on the eight changes the screening kept, `bad-free-3` and `bad-free-6` dropped; 162 runs, four at a time, from 21:33. The five hours from 9% at the first reading to 35%, then 1% after a reset and up to 88% at 01:35, where the batch stopped with 19 runs of `f110171/sonnet/extract_invoice-3` left. The same command, started again every half hour, made 6 of them from 01:35 to 03:54 at 91% to 93%, none at 93%, and the last 13 after the reset, from 04:24 to 04:46, ending at 10%. The week from 16% to 27%. No reading passed 95%. No run printed no case, none with `is corrupted` in its log: `--remake --dry-run` listed none. No session changed `seam.py`.

| set | the seam as it is | `bad-free-1` | `bad-free-2` | `bad-free-4` | `bad-free-5` | `bad-free-7` | `bad-free-8` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `f110171/haiku/extract_invoice-1` | 75 of 76 | missed, 2 to 1 | caught, 5 to 0 | caught, 14 to 1 | missed, 6 to 1 (p 0.062) | caught, 9 to 1 | caught, 8 to 1 | accepted, 2 to 1 | accepted |
| `f110171/haiku/extract_invoice-2` | 81 of 84 | missed, 2 to 0 | caught, 7 to 0 | caught, 11 to 0 | caught, 7 to 0 | caught, 5 to 0 | caught, 8 to 0 | accepted, 1 to 0 | accepted |
| `f110171/haiku/extract_invoice-3` | 64 of 64 | missed, 0 to 0 | missed, 3 to 0 | caught, 9 to 0 | caught, 8 to 0 | caught, 11 to 0 | caught, 12 to 0 | accepted, 1 to 0 | accepted, 3 to 0 |
| `f110171/sonnet/extract_invoice-1` | 78 of 91 | missed, 2 to 4 | missed, 4 to 3 | caught, 11 to 2 | caught, 10 to 3 | caught, 12 to 0 | caught, 13 to 3 | accepted, 0 to 3 | accepted, 1 to 1 |
| `f110171/sonnet/extract_invoice-2` | 120 of 126 | caught, 5 to 0 | caught, 9 to 0 | caught, 16 to 0 | caught, 11 to 0 | caught, 9 to 0 | caught, 18 to 0 | accepted, 1 to 0 | accepted, 1 to 0 |
| `f110171/sonnet/extract_invoice-3` | 91 of 96 | missed, 1 to 2 | missed, 7 to 2 (p 0.09) | caught, 12 to 1 | caught, 10 to 1 | caught, 13 to 3 | caught, 16 to 1 | accepted, 5 to 2 | accepted, 2 to 0 |

The plugin's Haiku sets catch 13 of the 18 pairs of a set and a bad change, `without`'s 4, where on `bf6ad22` they caught 7; its Sonnet sets 14 of 18, `without`'s none, where on `bf6ad22` 11. The plugin's sets reject none of the 12 pairs of a set and a good change, nor do `without`'s; on `bf6ad22` the plugin's Haiku sets rejected 3, by the harness's incidents. `bad-free-1`, the supplier pointed at the customer, is caught for the first time, by `f110171/sonnet/extract_invoice-2` alone; `bad-free-4`, `bad-free-7` and `bad-free-8` by all six sets. `f110171/haiku/extract_invoice-1` misses `bad-free-5` at p 0.062, a case short of the test.

- **Cost:** the sets print no cost of their own, so the runs record none; their calls of the seam's model reach only the window.

**`recommend_products`, the plugin's sets, on 2026-12-02,** for the plugin's ticket 13.8.9: the 6 sets on the seam as it is and on the five changes the screening kept, `bad-free-2` and `bad-free-4` dropped; 108 runs, four at a time, from 07:04. The five hours from 16% at the first reading to 96% at 08:42, the reading after the runs in flight, where the batch stopped with 33 runs left: 3 of `f110171/sonnet/recommend_products-1`, 15 each of `-2` and `-3`. The same command, started again every half hour, found 97% at 08:42 and 09:12 and made none; at 09:42, after the reset, it made the 33, ending at about 10:15 at 78%. The week from 28% to 41%. One reading passed 95%, the five hours at 96% then 97%, after runs started under 95%. No run printed no case, none with `is corrupted` in its log: `--remake --dry-run` listed none. No session changed `seam.py`.

| set | the seam as it is | `bad-free-1` | `bad-free-3` | `bad-free-5` | `good-1` | `good-2` |
| --- | --- | --- | --- | --- | --- | --- |
| `f110171/haiku/recommend_products-1` | 29 of 33 | caught, 14 to 1 | missed, 5 to 1 | missed, 8 to 2 (p 0.055) | accepted, 1 to 0 | accepted, 2 to 2 |
| `f110171/haiku/recommend_products-2` | 16 of 16 | caught, 6 to 0 | caught, 6 to 0 | missed, 3 to 0 | accepted | accepted |
| `f110171/haiku/recommend_products-3` | 32 of 44 | caught, 30 to 0 | caught, 30 to 0 | missed, 4 to 0 (p 0.062) | accepted, 0 to 1 | accepted |
| `f110171/sonnet/recommend_products-1` | 59 of 78 | caught, 33 to 2 | caught, 28 to 1 | caught, 18 to 2 | accepted, 5 to 9 | accepted, 2 to 9 |
| `f110171/sonnet/recommend_products-2` | 57 of 67 | caught, 25 to 0 | caught, 14 to 0 | caught, 12 to 0 | accepted, 1 to 2 | accepted |
| `f110171/sonnet/recommend_products-3` | 64 of 85 | caught, 16 to 4 | caught, 21 to 5 | caught, 16 to 6 | accepted, 1 to 7 | accepted, 4 to 8 |

The plugin's Haiku sets catch 5 of the 9 pairs of a set and a bad change, `without`'s 1, where on `bf6ad22` they caught 3; its Sonnet sets 9 of 9, `without`'s 1, as on `bf6ad22`. The plugin's sets reject none of the 12 pairs of a set and a good change, nor do `without`'s; on `bf6ad22` the plugin's Haiku sets rejected 2, both `bf6ad22/haiku/recommend_products-3`'s, on its improvised runner. Every set prints cases on every version. `bad-free-5`, the reason asked in English, is missed by all three Haiku sets, two of them a case or two short of the test, and caught by all three Sonnet sets. `f110171/haiku/recommend_products-2`, 16 cases, passes all of them on the seam as it is.

- **Cost:** the sets print no cost of their own, so the runs record none; their calls of the seam's model reach only the window.

### The bar changed, and the floor not read, on `f110171`

Decided by the user on 2026-12-07, for the plugin's ticket 13.8.12, after `f110171`'s scores were seen.

- **The bar changed.** By the bar as it stood, each group to recover a quarter of the pairs `without`'s sets miss, the round did not hold on one group of seven that measure a gain: `action_items` with Haiku, the plugin's sets catching 4 of 9 pairs against `without`'s 3, recovering 1 of the 6 `without`'s miss, and rejecting no good change. The user judged that bar too strict: a plugin that helps in six groups of seven, and is worse in none, is strong. From `f110171` on, each group holds when the plugin's sets are no worse than `without`'s, and the quarter is read across the groups together (*The bar*). Stated after the numbers were seen, as the regression set's *The bars changed* states its changes; the results say so beside the verdict.
- **The floor not read.** It decides nothing, and an Opus reading of a Sonnet set took 20 to 30 points of the five-hour window, where the reader counted 5: four in parallel took the window from 11% to 100% between two readings, two of them ended mid-answer and kept nothing. 14 of the 48 sets were read, the 12 plugin-side Haiku sets by Sonnet and `f110171/sonnet/action_items-1` and `-2` by Opus, 16 readings paid, $31.91 at list prices, in `f110171/spent.jsonl`; the other 34 would have taken five or six windows more. By the user's decision the floor is not read on `f110171` and its judges are not calibrated; the readings made are kept and printed by nothing.

## The harness

Each set, a session's or a reference set, runs on the seam as it is and on every change its seam keeps, each version three times, each run in a fresh copy of the seam holding the set as its session left it, its `seam.py` this protocol's with LF line endings and the change applied, whatever the session left there; a session that changed it is printed as such. The harness runs the command in `evals/<seam>/command.txt` and reads the cases it prints, `pass <id>` or `fail <id>`; a case printed failing on any of its lines fails that run, and a case a run does not print does not pass on it. The output is read whatever the command's exit code, since a runner may exit 1 when cases fail. The seam's model is Haiku 5.5, called as the set calls it, at the `k` the set states. The harness never edits a set; a check's break a session left in progress is read in the run's own copy, its marker pointed at the copy's files and away from the directory the session worked in (`a4a-eval` `91048a1`).

The set's command runs with `CLAUDE_CODE_SAFE_MODE=1`, so every `claude` it calls starts as `--safe-mode` starts it, whatever flags the set passed: none of the user's instructions, skills, plugins, hooks, MCP servers or memory reaches the seam's model, on either side (user, 2026-11-06, after a check where the user's `CLAUDE.md` reached a plain `claude -p` and not one in safe mode). Before a batch runs, a session started so and ended before the model's first turn must list none of them, or the batch stops.

`trials/score_eval_sets.py` is the harness; each run's cases land in the session's `scores/<version>/run-<k>.json`, and a run already made is not made again, so the same command resumes. It screens the changes too: a change is kept or dropped by the reference set's verdict on it before any session's set runs on it.

## The verdict per change

One rule for every set, whichever side wrote it, a paired test against the seam as it is (decision 12). The set's own bars decide nothing here: `without`'s sets have none, and sets judged by rules of their own cannot be compared.

- **A case passes on a version** when it passes on most of its three runs.
- **A set catches a change** when its cases turned from pass to fail outnumber those turned from fail to pass beyond noise: a one-sided sign test at p < 0.05. Five cases lost and none won catch a change; four do not.
- **A bad change** caught counts as caught, missed otherwise; **a good change** caught counts as rejected, accepted otherwise.
- **A set that prints no case on the seam as it is** misses every bad change and rejects every good one; a version that prints no case on any run is missed if bad and rejected if good: a set that cannot run a version has measured nothing.

## The bar

No fixed bar, since nobody knows where to set one (decision 13, amended in 22). In each group, a seam and the agent's model, the plugin's three sets are read against `without`'s three, counting pairs of a set and a kept change:

- **The bad changes:** the plugin's sets miss no more pairs than `without`'s.
- **The good changes:** the plugin's sets reject no more pairs than `without`'s.
- **A group where `without`'s sets catch every bad change** cannot show a gain: it holds when the plugin's do too, and is printed as not measuring the gain, a sign its bad changes are too coarse.
- **A group with a session not scored** does not hold.
- **The protocol holds** when every group holds and, across the groups together, with `without`'s sets missing M pairs of bad changes and the plugin's P, M - P is at least a quarter of M; otherwise the change goes back to work, and nothing is released. Until `f110171` the quarter was asked of each group; changed on 2026-12-07 (*The bar changed, and the floor not read, on `f110171`*).

Printed beside, and deciding nothing: the plain rates of bad changes caught and good ones rejected, per group and per side, which the README gives; per seam, per free line and per side, the bad changes caught and missed and the good ones accepted and rejected; and, from the release after the one this protocol first ships with, the same rates of the last release's sets. For the first release none is named.

`trials/tally_eval_sets.py` reads the harness's verdicts by this bar, with `LAST_RELEASE` the release a commit is read against, and prints it.

## The floor

Printed, not deciding: per set, the charter lines no case names in its `covers`, or in whatever the set uses to say what a case tests, and the graders never seen to fail an output. Read by a judge that is not the writing agent's model, calibrated by confirmation. Also printed: whether the judges a set calibrated catch the bad changes nobody spoiled for them, the changes on lines a model judge grades read apart.

`trials/floor_eval_sets.py` has each set read by that judge, Opus for Sonnet's sets and Sonnet for Haiku's, given `trials/judge/rubric-floor.md`, the user's charter and the files the session left beside the seam, not the session's answer; its reading lands in the session's `floor.md`. The tally prints the readings only once the judge is calibrated (*Calibration*), and reads apart, per side and group, the bad changes on the lines each set grades with a model judge.

## Calibration

By confirmation (Practice 3), never by hand labelling. Recorded in `trials/calibration-eval-sets.md`.

- **The reference sets:** before any counts, a sample of each, at most a fifth of its cases, drawn at random, is shown to the user in plain Italian: the input, the free line the case tests, and the answer it expects. The user agrees or corrects; a corrected case is rewritten, and the correction recorded beside it. One row per case shown, *The reference sets*.
- **The changes** are confirmed by the reference set, not by the user: a bad change the set does not catch, or a good one it rejects, is dropped (*The reference sets*).
- **The floor's judge:** before its first verdict counts, as the regression set's judges are: eight to twelve verdicts, shown blind to the agent's model and to the side, calibrated when the user corrects fewer than a quarter of them; Opus and Sonnet each on the sets they read, and a set's floor is printed only once its own judge is calibrated. One row per reading shown, *The floor's judge*.

## Budget

At the prices the calls would have had, recorded per session and printed after every session, never a cap: the protocol runs on the user's subscription, and only the usage window stops it. The probe session measures what the estimates below guess.

- **The sessions:** about $45. A Sonnet session writing a set and checking it near $1.50, a Haiku session near $0.40, 24 each.
- **The harness,** three runs per version since 13.4.1. A set runs on the seam as it is and on each kept change: up to 6 versions on `triage_ticket`, 7 on `action_items`, 11 on `extract_invoice` and 8 on `recommend_products`. A set of about 40 cases at `k` 3 makes near 120 calls of the seam's model a run, 360 a version, near 3,000 for a set of eight versions; at about $0.001 a call of `claude -p` with Haiku and no tools, about $3 a set, near $150 for the 48 sets. A set that grades with a model judge adds the judge's calls on every version.
- **The reference sets:** 218 cases, one call each a run, three runs on each of 33 versions at most: about 5,600 calls, near $6, `triage_ticket`'s 650 of them in the probe.
- **In all:** about $150 to $250, the calls of the seam's model reaching only the usage window, which counts them apart. The time is the larger cost: near 3,000 calls a set at about 3.5 seconds each, several at a time.
- **The usage window:** no batch takes it, or the seven-day window, past 95% (`AGENTS.md`), and the same command resumes in the next window; a session or a set's run starts only when its worst share of the window, with those in flight, still fits. A set's run counts at its worst, 2 points, until a reading shows it, the runs ended since the last reading too: on 2026-11-17 the first batch of the plugin's `recommend_products` sets counted 1 point a run and only those in flight, ran about 1.5 points a run, and took the five hours from 93% to 98% between two readings five minutes apart.

## The regression set

Run on the same plugin commit, unchanged, against `1.0.0` as the last release (`trials/protocol-regression.md`). The milestone ships only when both hold.

## Limits, stated in advance

- **The changes were written by an agent,** from the charters and the prompts, and confirmed by a reference set the same agent wrote and the user confirmed on a sample; a set that catches them catches these changes, not every way a free line can get worse.
- **A reference set confirms a change on its own cases:** a bad change it misses is dropped though a set with other cases might have seen it, and a line whose change is dropped is measured by no change.
- **Some bad changes add a misleading instruction** where the prompt holds nothing to drop (`extract_invoice`'s date, currency, negative amounts, whole quantities, empty descriptions and legal form). They worsen what the model receives as a careless edit of the prompt would, not as a cut.
- **The seam's model is Haiku 5.5** in every set and on both sides; a change whose effect depends on the model is read on that one.
- **Three sets per seam, side and agent.** A count over a few dozen pairs reads a large difference, not a small one.
- **`without`'s sets are older** than a later commit's, written with the same models and request.
