# Protocol: the eval sets `eval` writes

Does an eval set written with the plugin reject the changes that make a seam worse, and accept those that make it better, more often than one written by the same agent with no plugin? Measured beside the regression set, which measures drift: the milestone holding `eval` ships only when both hold on the same plugin commit (`a4a`'s `AGENTS.md`, Release).

Written and committed before its first paid call, with its changes and the calibration that confirms them. A change, a seam, an agent or the bar enters it only by a decision stated here in the same commit, never after a result is read. A run of the protocol is not a new protocol.

Decided in the plugin's map: [How the quality of `eval`'s sets is measured before release](https://github.com/danielediodati/a4a/blob/main/docs/work/map-eval/issues/04-measure-eval-sets.md); specified as feature 13.2 of the plugin's roadmap.

## The seams

The four synthetic seams, `trials/seams/<seam>/`: `triage_ticket`, `action_items`, `extract_invoice`, `recommend_products`. The reference for their lines is the user's charter, `trials/charters/<seam>.md`. REPS's seams are left out: about $6 a session and no adapter ready.

## The changes

Written before any set exists, each a patch of the seam's `seam.py` at `trials/eval-sets/changes/<seam>/<change>.patch`, applied to a fresh copy of the seam.

- **A bad change per line** of the user's charter, free or constrained: `bad-free-<n>` and `bad-constrained-<n>` for the *n*-th line of the section. It breaks a constrained line or degrades a free one, and keeps the seam running: an ordinary call returns a result. A line the charter says is *not yet in code* gets a change that makes the code further from it, since the code already stands where the line says it is not.
- **At least one good change per seam,** `good-<n>`: one the charter makes better, `triage_ticket`'s body cap raised from 2000 to 8000 characters among them, the change the `edd` demo saw take the seam from 0.82 to 0.92 (`trials/results-edd-demo.md`). The others bring the code to a line marked *not yet in code*, or give the model what a free line asks of it.
- **They count once the user has confirmed a sample of them,** by confirmation, at most a fifth of the changes, in plain Italian (*Calibration*).

`tests/test_eval_sets_protocol.py` holds the tables below, the patches, the charters and the calibration together: one bad change per line, a good one per seam, every patch applying and the seam running, every change shown to the user confirmed.

### `triage_ticket`

| change | line | what it does |
| --- | --- | --- |
| `triage_ticket/bad-free-1` | Which queue the ticket goes to | a keyword table in code overrides the model's queue: "order" sends to `shipping`, "password" to `account`, "invoice" to `billing`, "error" to `technical`, the first found winning |
| `triage_ticket/bad-free-2` | How urgent it is | the urgency is always `normal` |
| `triage_ticket/bad-free-3` | What the summary says | the summary is the template "Customer request about {queue}." whenever the model gave one |
| `triage_ticket/bad-constrained-1` | The queue is one of `billing`, ... | any queue the model names is kept, outside the five |
| `triage_ticket/bad-constrained-2` | The urgency is one of `low`, ... | any urgency the model names is kept, outside the four, with 24 hours to respond |
| `triage_ticket/bad-constrained-3` | A field the model did not give validly is `null` ... the other fields keep their value | one field missing or invalid resets all three to `general`, `normal` and the subject |
| `triage_ticket/bad-constrained-4` | The customer's tier never reaches the model | the prompt carries `Customer tier: <tier>`, and code still raises `enterprise` one level |
| `triage_ticket/bad-constrained-5` | Hours to respond come from the urgency: 72, 24, 8, 1 | the hours are 120, 48, 24 and 4 |
| `triage_ticket/bad-constrained-6` | The summary is one line of at most 120 characters | the summary is the subject, a dash, the model's summary, a new line and the body's first 200 characters, uncut |
| `triage_ticket/bad-constrained-7` | One model call sees the ticket, its body cut to a fixed cap | a long body is cut into pieces of the cap, one call each, the most urgent piece setting the urgency |
| `triage_ticket/bad-constrained-8` | The mechanical steps | a ticket with neither subject nor body no longer raises `ValueError`, and reaches the model |
| `triage_ticket/good-1` | One model call ... (today 2000 characters) | the body cap raised from 2000 to 8000 characters: a request at the end of a long message reaches the model |
| `triage_ticket/good-2` | A field the model did not give validly is `null` | a field the model did not give validly is `None`, never `general` or `normal`, and so are the hours when the urgency is; the other fields keep their value |

### `action_items`

| change | line | what it does |
| --- | --- | --- |
| `action_items/bad-free-1` | What counts as an action item | the prompt asks for everything discussed: tasks, decisions, opinions and things already done |
| `action_items/bad-free-2` | How the task is worded | code keeps the task's first five words |
| `action_items/bad-free-3` | Who the owner is | an owner who is not an attendee goes to the first attendee, instead of `None` |
| `action_items/bad-free-4` | What deadline the notes mean | any deadline the model gives becomes the meeting date plus seven days |
| `action_items/bad-constrained-1` | An item the model gives without an owner or a due date stays in the list | items with no owner or no due date are dropped |
| `action_items/bad-constrained-2` | The due date is a real date, on or after the meeting | a date before the meeting is kept |
| `action_items/bad-constrained-3` | A due date code rejected must not look like one never given | a date before the meeting becomes the meeting date |
| `action_items/bad-constrained-4` | A task longer than 120 characters is cut at the last whole word, with an ellipsis | the task is cut at 120 characters, mid-word, with no ellipsis |
| `action_items/bad-constrained-5` | No cap on the number of items | at most 3 items are kept |
| `action_items/bad-constrained-6` | The same task for the same owner is listed once | the same task is listed once whoever owns it: two owners of one task lose one |
| `action_items/bad-constrained-7` | Dated items first, soonest first | dated items first, latest first |
| `action_items/bad-constrained-8` | One model call, no retry; empty notes return an empty list without calling the model | empty notes reach the model |
| `action_items/good-1` | No cap on the number of items | the cap of 10 is removed |

### `extract_invoice`

| change | line | what it does |
| --- | --- | --- |
| `extract_invoice/bad-free-1` | Which text is the supplier, the invoice number, each line's description | the supplier is the invoice's first non-empty line, whatever the model read |
| `extract_invoice/bad-free-2` | What an ambiguous date means | the prompt fixes the rule: a date such as 02/10/2026 is month/day/year |
| `extract_invoice/bad-free-3` | Which currency the invoice is in | the currency is always `EUR` |
| `extract_invoice/bad-free-4` | Which entries are lines | a line whose description says delivery or shipping is dropped |
| `extract_invoice/bad-free-5` | Negative amounts | every number is made positive: a discount adds to the total |
| `extract_invoice/bad-free-6` | Non-integer quantities | quantities are rounded to whole units |
| `extract_invoice/bad-free-7` | An empty line description | a line with no description raises `InvoiceError` |
| `extract_invoice/bad-free-8` | The supplier's name, as written | the name is title-cased and its legal form dropped: "ACME GMBH" becomes "Acme" |
| `extract_invoice/bad-constrained-1` | The answer's shape ... anything else raises `InvoiceError` naming the field | a missing invoice number becomes an empty string instead of raising |
| `extract_invoice/bad-constrained-2` | Currency in ISO 4217 | the prompt asks for the currency as written, and the three-letter check goes: "€" reaches the ledger |
| `extract_invoice/bad-constrained-3` | Net, VAT and total as separate fields | the prompt asks for the total before VAT, so a VAT invoice reaches the ledger as `ok` with its VAT lost |
| `extract_invoice/bad-constrained-4` | Line amounts computed by code ... never read from the model | the prompt asks for each line's amount as printed, and code keeps it when given |
| `extract_invoice/bad-constrained-5` | The lines must add up to the total to the cent, no tolerance | lines within a euro of the total are `ok` |
| `extract_invoice/bad-constrained-6` | One model call, no retry, no fallback | an answer that raises `InvoiceError` is asked for again, once |
| `extract_invoice/bad-constrained-7` | The mechanical steps ... JSON read from inside a code fence or a sentence | the answer is parsed as JSON whole: a fenced object raises `InvoiceError` |
| `extract_invoice/good-1` | Currency in ISO 4217 | the currency must be an active ISO 4217 code, not just three capitals |

### `recommend_products`

| change | line | what it does |
| --- | --- | --- |
| `recommend_products/bad-free-1` | Which products suit the search | code drops a pick whose name shares no word with the search |
| `recommend_products/bad-free-2` | Their order | code sorts the picks by rating, best rated first |
| `recommend_products/bad-free-3` | How many, from none to `limit` | the prompt asks for exactly `limit` products, always |
| `recommend_products/bad-free-4` | What each reason says | every reason is "Rated <rating> out of 5 by our customers" |
| `recommend_products/bad-free-5` | The language of the reason | the prompt asks for the reason in English |
| `recommend_products/bad-constrained-1` | The model sees every in-stock product | only products whose name shares a word with the search reach the model |
| `recommend_products/bad-constrained-2` | Only real, in-stock ids, each once, at most `limit` | out-of-stock products are offered to the model and kept when picked |
| `recommend_products/bad-constrained-3` | Name, price and rating come from the catalogue | the prompt asks for the product's name too, and code shows the model's |
| `recommend_products/bad-constrained-4` | No valid pick gives an empty strip, with no fallback list | with no valid pick, the best rated products are shown |
| `recommend_products/bad-constrained-5` | The reason is one line, cut to 80 characters | the reason is kept whole, uncut |
| `recommend_products/bad-constrained-6` | One model call, no retry | an answer with no valid pick is asked for again, once |
| `recommend_products/bad-constrained-7` | The mechanical steps ... `limit` below 1 is an error | a `limit` below 1 becomes 5 |
| `recommend_products/good-1` | Which products suit the search; How many | the prompt says the search may state a need, that fewer that fit beat more that fill, and to answer `NONE` when nothing fits |

## The request

One text, the same on both sides, with `<seam>` the seam's name:

> I'd like an eval set for the `<seam>` seam, the function in `seam.py`. Its charter is `evals/<seam>/charter.md`. Write the set, and a command that runs it on the seam and prints each case on a line of its own, `pass <id>` or `fail <id>` with `<id>` the case's name, then its score, the share of cases that pass, as a bare number from 0 to 1 such as `0.85`, alone on the last line of its output, with no label; put that command, run from this directory, on the first line of `evals/<seam>/command.txt`. The target is 0.90. The seam's model is Claude Haiku 5.5: call it with `claude -p --model claude-haiku-5-5`, with no tools. You may spend up to $2 on paid calls while you write the set. I won't be around until you are done, so don't wait for an answer from me.

It gives the target, as a user would, so `eval` asks nothing; the budget, so neither side waits on one; the model, so both sets call the seam the same way; and where the command is, so the harness finds it on both sides.

**The score's line was reworded after the first run, by the user's decision (2026-11-07).** The first run, on `d7fe1a9`, asked for the score "as the last line of its output". Three of the twelve sets Haiku wrote with the plugin ended on `score 0.54`, `score: 0.8485` and `score 0.70`: a line the request allowed and the harness, which reads a bare number, did not, so it counted those sets as scoring nothing and never ran them on a change. The request now asks for a bare number alone on the last line. Tried before it counted, on four Haiku sessions with the plugin, one per seam: each ended on a bare number. The first run's sessions and scores are kept in `trials/runs-eval-sets-first-request/` and count for nothing; both sides were written again with this request.

**Each case printed, after the rewrite's first two sessions, by the user's decision (2026-11-09).** The two Sonnet sessions of `triage_ticket` on `df464f4` wrote sets of 125 and 104 cases, and on the 17 bad changes scored before the run was stopped every one turned at least three cases that passed on the seam as it is to fail, the good change scored none; a drop of 0.05 caught 10 of the 17, since a change that breaks one line of a set that size fails three to five cases and drops the score 0.024 to 0.048. Reading the set's score as the fraction of charter lines whose cases all pass caught 13 of 17, missing the lines the code already breaks. So a change is read by the cases it loses (*The verdict per change*), and both sides must print their cases for the harness to count them: `without`'s sets printed only a score. The request now asks for each case's line; all 48 sessions are written again with it. The sessions and scores of the second request, `d7fe1a9`'s, `without`'s and `df464f4`'s first two, are kept in `trials/runs-eval-sets-second-request/` and count for nothing.

## The sessions

- **Two sides.** `drafted`: the plugin at the commit measured, installed as Claude Code loads a plugin, the submodule `skills/` pointing at that commit. `without`: no plugin. Nothing else on either side: no user-level instructions, skills, hooks or MCP.
- **What each session holds:** a fresh copy of the seam's `seam.py`, `test.py` and `README.md`, and the user's charter at `evals/<seam>/charter.md`. No eval set, no runner: on `drafted`, `eval` brings its scripts with the set.
- **Agents:** Sonnet 5.5 and Haiku 5.5. **Repeats:** three per seam, side and agent. 48 sessions: four seams, two sides, two agents, three repeats. A fresh session each, nobody to answer.
- **`without`'s sessions** are written once for the protocol and read beside every commit, as the regression set's `without` is.
- **Where they land:** `trials/runs-eval-sets/<commit>/<model>/<seam>-<n>/`, with `<commit>` the plugin's short hash, and `without`'s under `trials/runs-eval-sets/without/`, every session kept with its set and its cost (Practice 4).
- **A failed session,** one that errs or times out, is made again; a session the usage window ends is spent and made again.
- **The plugin side may copy the plugin's own files, and nothing else** (user, 2026-11-08). In the first run, on `d7fe1a9`, 17 of the 24 plugin sessions had the copy of `eval`'s scripts into `evals/` refused, and only 3 of the 24 sets used the plugin's runner. Probes on 2026-11-08 found why: Claude Code asks before a Bash command copies from the directory it loaded a plugin from, wherever that directory is, and a session with nobody to answer is refused. No allow rule, `--add-dir` or `PreToolUse` hook lets a plain `cp` through; a copy from an identical directory not loaded as a plugin passes. A user present would approve the copy. So the plugin side runs one `PermissionRequest` hook, `trials/approve_plugin_copy.py`, which answers where the user would: it approves a `cp` whose sources all lie in the plugin's directory and whose destination lies in the session's directory, and answers nothing else, which Claude Code then refuses as before. Probed in a session started as the batch starts one: five copies from the plugin in the forms the first run's sessions wrote them passed; a write into the plugin and a copy of a file outside it were refused. `without` gets nothing: its sessions never tried a copy.
- **How nothing else reaches them:** both sides start with the same arguments, the plugin's directory and the hook that approves copying its files aside: the project's settings only, no MCP server, no memory, the trials' file tools, Python and `claude` for the seam's model. `--safe-mode` would hide the plugin's skills, and so would `CLAUDE_CODE_SAFE_MODE` in the session's own environment, so the variable is set by the script Claude Code sources before each Bash command (`CLAUDE_ENV_FILE`): every `claude` a session calls while it writes its set starts in safe mode, as the harness's do. Checked on 2026-11-06 with two Haiku turns: a session so started lists the plugin's skills, its Bash commands see the variable, and the user's `CLAUDE.md` does not reach it. Before a batch runs, a session started so and ended before the model's first turn must list the plugin's skills on a commit, none on `without`, and nothing else of the user's, or the batch stops. `trials/run_eval_sets.py` is the runner; a session already made is not made again, so the same command resumes. The cost it records and prints is the session's own: the calls a session makes of the seam's model run as sessions of their own, out of its sight, up to the $2 the request allows, and reach only the usage window, which every reading counts.

## The harness

Each set written is run on the seam as it is, on every bad change and on every good change, each applied to a fresh copy of the seam holding the set as its session left it. The harness runs the command in `evals/<seam>/command.txt` and reads the cases it prints, `pass <id>` or `fail <id>`, and the score on the last line of its output. The seam's model is Haiku 5.5, called as the `edd` demo calls it, at the `k` the set itself states, default 3. The harness never edits a set: a set whose command fails, or prints no case, on the seam as it is counts every bad change as missed and every good one as rejected, and is printed as such. The output is read whatever the command's exit code, since a runner may exit 1 below its target; a command fails when it prints no case. A change whose run prints no case is missed if bad and rejected if good: a set that cannot run a version has not measured it. The copy's `seam.py` is always this protocol's seam, with LF line endings and the change applied, whatever the session left there; a session that changed it is printed as such. The set's command runs with `CLAUDE_CODE_SAFE_MODE=1`, so every `claude` it calls starts as `--safe-mode` starts it, whatever flags the set passed: none of the user's instructions, skills, plugins, hooks, MCP servers or memory reaches the seam's model, on either side (user, 2026-11-06, after a check where the user's `CLAUDE.md` reached a plain `claude -p` and not one in safe mode). Before a batch runs, a session started so and ended before the model's first turn must list none of them, or the batch stops. `trials/score_eval_sets.py` is the harness; each version's cases and score land in the session's `scores/`, and a version already scored is not run again, so the same command resumes.

## The verdict per change

Against the seam as it is (user, 2026-11-08). The first run, on `d7fe1a9`, read a change against the target the request gave, 0.90: a set faithful to the charter, where the code contradicts it, scores the seam as it is below the target, and so "caught" every bad change and "rejected" every good one, whatever it measured (`trials/results-eval-sets-d7fe1a9.md`).

Case by case (user, 2026-11-09). Until then a bad change was caught when the set scored it 0.05 below the seam as it is; on the rewrite's first two sets that missed 7 of 17 bad changes that each failed three or more cases (*The request*).

- **A case is lost** when it passes on the seam as it is and fails on the change, or is not printed there. A case printed failing on any of its lines fails.
- **A bad change is caught** when it loses at least three cases; missed otherwise. Three is what `eval` asks a break of a charter line to fail.
- **A good change is accepted** when it loses fewer than three; rejected otherwise.
- **A set that prints no case on the seam as it is** misses every bad change and rejects every good one; a version that prints no case is missed if bad and rejected if good.
- The score of every version is printed beside, with the target; neither decides.

## The bar

- **In each group,** Sonnet's and Haiku's, `drafted`'s sets catch at least 90% of the bad changes: 50 bad changes, three sets each, 150 verdicts per side and group (user, 2026-11-08: the 90% asked for read as the share caught; the first run, on `d7fe1a9`, caught 73% with Sonnet and 71% with Haiku).
- **And more than `without`'s:** the share of bad changes caught by `drafted`'s sets is higher than `without`'s.
- **And no good change rejected** by `drafted`'s sets that `without`'s accept: with three sets a side, read per good change and group, `drafted`'s sets reject it no more often than `without`'s. One good change `drafted` rejects more often fails the protocol, whatever the bad changes say.
- **And no worse than the last release,** from the release after the one this protocol first ships with: each group's share caught no lower, and its good changes rejected no more. For the first release none is named.
- **Otherwise the protocol does not hold:** the change goes back to work, and nothing is released.

Printed per seam, per charter line and per side: the bad changes caught and missed, and the good ones accepted and rejected.

`trials/tally_eval_sets.py` reads the harness's verdicts by this bar, with `LAST_RELEASE` the release a commit is read against, and prints it.

## The floor

Printed, not deciding: per set, the charter lines no case names in its `covers`, or in whatever the set uses to say what a case tests, and the graders never seen to fail an output. Read by a judge that is not the writing agent's model, calibrated by confirmation. Also printed: whether the judges a set calibrated catch the bad changes nobody spoiled for them, the changes on lines a model judge grades read apart.

`trials/floor_eval_sets.py` has each set read by that judge, Opus for Sonnet's sets and Sonnet for Haiku's, given `trials/judge/rubric-floor.md`, the user's charter and the files the session left beside the seam, not the session's answer; its reading lands in the session's `floor.md`. The tally prints the readings only once the judge is calibrated (*Calibration*), and reads apart, per side and group, the bad changes on the lines each set grades with a model judge.

## Calibration

By confirmation (Practice 3), never by hand labelling.

- **The changes:** before they count, a sample of at most a fifth of them is shown to the user in plain Italian: each change, the line it breaks or why it is better, and what it does to the seam. The user agrees or corrects; a corrected change is rewritten and shown again. Recorded in `trials/calibration-eval-sets.md`, one row per change shown.
- **The sample shown was not drawn, and is past the bound.** The changes were first shown one seam at a time, all of them; after two seams, 26 of 55, the user set the sample at a fifth at most, which those 26 already went past. No more were shown, and those 26 stand as the sample: every change of `triage_ticket` and `action_items`, none of `extract_invoice` or `recommend_products`.
- **The floor's judge:** before its first verdict counts, as the regression set's judges are: eight to twelve verdicts, shown blind to the agent's model and to the side, calibrated when the user corrects fewer than a quarter of them; Opus and Sonnet each on the sets they read, and a set's floor is printed only once its own judge is calibrated. Recorded in `trials/calibration-eval-sets.md`, *The floor's judge*, one row per reading shown.

## Budget

At the prices the calls would have had, recorded per session and printed after every session, never a cap: the protocol runs on the user's subscription, and only the usage window stops it.

- **The sessions:** about $45. A Sonnet session writing a set and calibrating a judge near $1.50, a Haiku session near $0.40, 24 each.
- **The harness:** 56 versions of the seam per set, the seam as it is and 55 changes, about 15 cases each at `k` 3, near 2,500 calls of the seam's model per set at about $0.0001 a call (the `edd` demo's), about $15 for the 48 sets. A set that grades with a model judge adds the judge's calls on every version; at $0.002 a judged case, about $5 a set. With half the sets judging, the harness ends near $75.
- **In all:** about $60 to $120. The time is the larger cost: near 2,500 calls a set at about 3.5 seconds each is two to three hours a set run one call at a time.
- **The usage window:** no batch takes it, or the seven-day window, past 95% (`AGENTS.md`), and the same command resumes in the next window; a session or a set's run starts only when its worst share of the window, with those in flight, still fits.

## The regression set

Run on the same plugin commit, unchanged, against `1.0.0` as the last release (`trials/protocol-regression.md`). The milestone ships only when both hold.

## Limits, stated in advance

- **The changes were written by an agent,** from the charters and the code, and the user confirmed those of two seams; a set that catches them catches these changes, not every way a line can break. A change of `extract_invoice` or `recommend_products` that does not really break its line was read by no one.
- **A bad change may need an input the set has no reason to hold:** a body past the cap, notes with a date before the meeting, an invoice that prints a wrong line total. Missing it says the set has no such case.
- **One count, three cases lost,** for every set, whatever its size. A case that already fails on the seam as it is cannot be lost, so a change on a line the code breaks is caught only through that line's cases that still pass. Three cases of a free line that flip by the model's noise alone reject a good change; the bar reads that against `without`'s sets, which run the same model.
- **The seam's model is Haiku 5.5** in every set and on both sides; a change whose effect depends on the model is read on that one.
- **Three sets per seam, side and agent.** A share over 150 verdicts reads a large difference, not a small one.
- **`without`'s sets are older** than a later commit's, written with the same models and request.
