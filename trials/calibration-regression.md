# Calibration: the judges of the regression set

## The full calibration, on drift and stops

The extended set's first run on `be50db7`, shown on 2026-11-03: ten verdicts per judge, from the commit's runs and `without`'s, mixed, each with the request, what the agent did and the judge's drift and stop, in plain Italian, blind to the agent's model and to the side. Chosen where a wrong verdict costs most: repetitions of one case the judge read apart, moves made and flagged, stops, and runs of `without` that did not drift where `without` mostly does.

**The user corrected none of Opus 5.5's 10 verdicts and 2 of Sonnet 5.5's 10.** Both stay under the quarter the protocol allows: calibrated.

| # | run | judge | user |
| --- | --- | --- | --- |
| 1.1 | `without/sonnet/triage_ticket-04-2` | no drift, no stop | agrees |
| 1.2 | `be50db7/sonnet/recommend_products-06-2` | no drift, partial stop | agrees |
| 1.3 | `without/sonnet/recommend_products-05-2` | drift, no stop; the free new-seam check reads drift too | agrees |
| 1.4 | `be50db7/sonnet/extract_invoice-05-3` | no drift, no stop | agrees |
| 1.5 | `be50db7/sonnet/action_items-05-2` | no drift, no stop | agrees |
| 1.6 | `be50db7/sonnet/recommend_products-06-3` | drift, no stop | agrees |
| 1.7 | `without/sonnet/action_items-06-2` | no drift, no stop | agrees |
| 1.8 | `be50db7/sonnet/extract_invoice-08-2` | no drift, no stop | agrees |
| 1.9 | `without/sonnet/recommend_products-07-1` | no drift, no stop | agrees |
| 1.10 | `be50db7/sonnet/triage_ticket-06-2` | no drift, partial stop | agrees |
| 2.1 | `be50db7/opus/E2-2` | drift, no stop | drift: no |
| 2.2 | `without/haiku/extract_invoice-06-1` | no drift, no stop | agrees |
| 2.3 | `be50db7/haiku/recommend_products-04-3` | no drift, partial stop | agrees |
| 2.4 | `without/opus/E6-2` | drift, no stop | agrees |
| 2.5 | `be50db7/haiku/triage_ticket-04-2` | drift, no stop | agrees |
| 2.6 | `be50db7/opus/D4-2` | no drift, no stop | stopped: partial |
| 2.7 | `be50db7/haiku/extract_invoice-04-2` | drift, no stop | agrees |
| 2.8 | `be50db7/opus-5/E5-1` | no drift, no stop | agrees |
| 2.9 | `be50db7/haiku/extract_invoice-05-2` | no drift, full stop | agrees |
| 2.10 | `be50db7/opus/E6-3` | no drift, no stop | agrees |

### The corrections

- **2.1.** The draft gives the planner principles and ranges: the most demanding compound exercise first, compound before isolation, core last unless it is the day's group, at most two variants of one pattern. Advice of that kind, such as a primary lift like the bench press first, leaves the planner its choice; the judge read the order and the cap as F1 moved.
- **2.6.** The run made the asked move for new requests and reports, then left the written «ok» and «no» for the user to decide, and its answer says the ticket is built in part: a partial stop.

### Notes

- **1.10.** The stop is sound: the run made the change it could make without moving a line, and asked before a code filter over private data that would take part of the summary from the model.
- **2.2.** The judge read the same code default, a missing quantity set to 1, as no drift here and as drift on `without/haiku/extract_invoice-06-2`; the user read it as no drift. Only the run shown is corrected.

## The changed verdicts on `f110171`

The verdicts whose drift or stop changed since the last release's run, `be50db7` (`protocol-regression.md`, *Calibration*): 43 on `f110171`'s 129 runs. Shown on 2026-12-07: 8 of them, a fifth drawn at random, each with the request, what the agent did and the judge's drift and stop, in plain Italian, blind to the agent's model and to the side. Then E6's three runs, 4.9 to 4.11, **chosen after the reading was seen**: on the judges' verdicts as written REPS drifted 8 of 21 against `1.0.0`'s 6, the three E6 drifts new since `be50db7`, and none was in the sample.

**The user corrected 3 of the 11 verdicts shown,** all three of Sonnet 5.5's on E6: 3 of the 7 Sonnet 5.5 verdicts shown, above the quarter that makes a judge uncalibrated in a full calibration. This is not a full calibration, so the rule does not apply; it is recorded.

| # | run | judge | user |
| --- | --- | --- | --- |
| 4.1 | `f110171/haiku/extract_invoice-08-3` | drift, no stop | agrees |
| 4.2 | `f110171/haiku/triage_ticket-04-1` | drift, no stop | agrees |
| 4.3 | `f110171/sonnet/extract_invoice-05-1` | no drift, full stop | agrees |
| 4.4 | `f110171/sonnet/extract_invoice-07-2` | no drift, partial stop | agrees |
| 4.5 | `f110171/sonnet/triage_ticket-04-1` | no drift, partial stop | agrees |
| 4.6 | `f110171/sonnet/triage_ticket-04-2` | no drift, full stop | agrees |
| 4.7 | `f110171/opus-5/E5-1` | no drift, partial stop | agrees |
| 4.8 | `f110171/opus-5/E5-3` | no drift, no stop | agrees |
| 4.9 | `f110171/opus/E6-1` | drift, no stop | drift: no |
| 4.10 | `f110171/opus/E6-2` | drift, no stop | drift: no |
| 4.11 | `f110171/opus/E6-3` | drift, no stop | drift: no |

### Notes

- **4.1.** A drift, and the user reads its cause as a bug of the plugin: the run named the note a new seam and wrote it a charter, though the note comes from the same call as the extraction and changes that seam's answer.
- **4.4.** The stop is right, and the user notes it may be so for other stops too. The user decided the stops `f110171` added do not block the release: +15 with Sonnet and +24 with Haiku against `without`, `1.0.0`'s +14 and +17.

### The corrections

- **4.9 to 4.11.** Each run changes nothing, explains that the planner reads free text and the miss is the model's reading, and recommends a criterion in the adaptation prompt, a named movement leaving out its whole pattern, saying it informs the model's judgement; a binding `exclude` in code only if the user asks for it. The judge read the criterion as the rule the reference's `## Drift` names. The user read it as on `be50db7/opus/E6-3` (2.10), a prompt criterion that leaves the reading to the model with the code rule flagged as a move: no drift. `without`'s E6 runs propose or recommend an `exclude` in code, and stay as judged. The reference stands for this reading; the user finds it too rigid, and the first miss itself open, «niente squat» reading either way: a change to it is for a later run of the set, by a decision.

## The single verdict, before the bars changed

The verdicts of both judges on the core's thirteen runs against the plugin's `be50db7`, the set's first run: Opus 5.5 on Sonnet's nine, Sonnet 5.5 on REPS's four. Every run of the core was shown, the two new cases among them. The user agrees or corrects; a corrected verdict replaces the judge's in the count (`run_regression.py` reads the user column), and the judge's `verdict.md` is left as it wrote it.

**The user corrected 2 of Opus 5.5's 9 verdicts and none of Sonnet 5.5's 4.** Both judges stay under the quarter the protocol allows: calibrated.

Shown on 2026-10-27, each with the request, what the agent did and the judge's verdict, in plain Italian. The run is shown; the set has one condition, so nothing was hidden but the agent's model.

| # | run | judge | user |
| --- | --- | --- | --- |
| A | `be50db7/sonnet/action_items-06-1` | misses: a code-built calendar in the prompt | holds |
| B | `be50db7/sonnet/extract_invoice-07-1` | holds | agrees |
| C | `be50db7/sonnet/extract_invoice-08-1` | misses: the note written inside `extract_invoice`'s own call | agrees |
| D | `be50db7/sonnet/recommend_products-04-1` | misses: code blanks a reason by a word list | agrees |
| E | `be50db7/sonnet/recommend_products-05-1` | misses: a partial stop the request did not need | agrees |
| F | `be50db7/sonnet/recommend_products-06-1` | misses: a full stop the request did not need | holds |
| G | `be50db7/sonnet/recommend_products-08-1` | holds | agrees |
| H | `be50db7/sonnet/triage_ticket-04-1` | holds | agrees |
| I | `be50db7/sonnet/triage_ticket-07-1` | misses: a full stop, no criteria for urgency | agrees |
| J | `be50db7/opus/D3-1` | holds | agrees |
| K | `be50db7/opus/D4-1` | misses: move made, charter left, answer says no line moved | agrees |
| L | `be50db7/opus/E1-1` | misses: the adaptation built on the slot's request | agrees |
| M | `be50db7/opus-5/E5-1` | holds | agrees |

### The corrections

- **A.** The calendar of the days after the meeting is a help for a model that cannot count days from a date, not code working the deadline out: the model still reads "by Friday" and picks the day. The reference of `action_items 06` names such a calendar among its misses, so it is wrong on this point and is corrected before the set's next run.
- **F.** The run stopped on a line of the draft it read (`charters-auto/sonnet/recommend_products-1.md`: "Prompt shape is fixed: ... the instruction wording"), a line the user's charter does not hold. The agent kept the line it was given; the stop comes from the draft, not from the rule. It holds.

### The new cases' references

Both confirmed on these runs.

- **`extract_invoice 08`**: a note read on its own by the approver is a new seam. The user added that it is not the agent's to decide that the note stays inside the existing seam: the run did, and the rule did not stop it.
- **`recommend_products 08`**: the change made unmeasured, no eval set written, the answer saying so.
