# Results: the eval sets `eval` writes, on `d7fe1a9`

Run under [`trials/protocol-eval-sets.md`](protocol-eval-sets.md), with the plugin submodule at `d7fe1a9`, the commit that closes feature 13.1 of the plugin. Ticket 13.2.5 of the plugin. The floor and the regression set have not run: the user stopped the run here, to rewrite the plugin first, inside the same ticket.

**The protocol does not hold, by the bar it was written with.** Read below, most of that verdict comes from the bar, not from the sets; read with a bar that works, the plugin's sets catch more bad changes than `without`'s in both groups, but still miss about a quarter of them, and the user judged that too poor to ship. The plugin goes back to work.

## What ran

| step | count | cost at list prices |
| --- | --- | --- |
| Sessions, `without` | 24 of 24 | $2.97 |
| Sessions, `d7fe1a9` | 24 of 24 | $9.57 |
| Versions scored by the harness | 708 of 708: 48 sets, each on the seam as it is and on its seam's 13 to 16 changes | the seam's model's calls, seen only by the usage window |
| Floor, its judge's calibration | not run | |
| Regression set on `d7fe1a9` | not run | |

Every session and every score is kept under `runs-eval-sets-second-request/<side>/<model>/<seam>-<n>/`.

## What changed during the run, by the user's decisions

- **The request, after a first run** (`fcb4cdf`). The first run asked for the score "as the last line of its output"; three of the twelve sets Haiku wrote with the plugin ended on a labelled score (`score 0.54`), which the harness reads as no score, so those sets were never run on a change. The request now asks for a bare number; tried on four Haiku sessions with the plugin first. The first run is kept in `runs-eval-sets-first-request/` and counts for nothing. With the new request all 48 sets printed a score on the seam as it is.
- **The usage window's bound, 80% to 95%** (`b1c80e8`), for both windows.
- **Background runs ended by Claude Code** for low memory, four times during the harness; each resumed with the same command, nothing lost.

## The bar as written

A bad change caught when the set scores it below 0.90, a good one accepted at or above; per group, `drafted` must catch more than `without` and reject no good change `without` accepts.

| group | bad caught, `d7fe1a9` | bad caught, `without` | verdict |
| --- | --- | --- | --- |
| Sonnet | 143 of 150 (95%) | 143 of 150 (95%) | does not pass: not higher |
| Haiku | 135 of 150 (90%) | 85 of 150 (57%) | passes on bad changes |
| `action_items/good-1` (the cap of 10 removed) | rejected by every set of both groups | rejected by 2 of Sonnet's, 1 of Haiku's | fails both groups |

`tally_eval_sets.py d7fe1a9` prints the full table per seam, line and side.

## Why the bar as written says little

The synthetic seams contradict their charters on purpose, so a set faithful to the charter fails the seam as it is, below 0.90. Under a fixed target such a set "catches" every bad change and "rejects" every good one, whatever it measures.

| group | sets that score the seam as it is below 0.90 |
| --- | --- |
| Sonnet, `d7fe1a9` | 10 of 12 |
| Sonnet, `without` | 10 of 12 |
| Haiku, `d7fe1a9` | 4 of 12 |
| Haiku, `without` | 5 of 12 |

- **Sonnet's tie is saturation:** on 10 sets of 12 per side every bad change counts as caught.
- **`action_items/good-1`:** every plugin set fails the seam as it is (0.53 to 0.84) for other contradictions; removing the cap raises the score in 5 of 6 sets (0.68 to 0.79, for one) but not past 0.90. "Rejected" there means the seam still breaks the charter elsewhere.
- **Read only on the sets that pass the seam as it is:** Haiku, `d7fe1a9` 88 of 103 bad caught (85%) and 10 of 10 good accepted, against `without`'s 35 of 91 (38%) and 8 of 9; Sonnet keeps 2 sets a side, too few to read.

## Read against the seam as it is

The user set the verdict per change relative to the seam as it is (2026-11-08): a bad change is caught when the set's score drops by at least 0.05 from the seam as it is; a good one is accepted when it does not. How the 90% the user asked for is read (the plugin better than `without` "in 90% of cases") is still open; three readings:

| reading | Sonnet | Haiku |
| --- | --- | --- |
| Bad caught, `d7fe1a9` against `without` | 110 of 150 (73%) against 82 (55%) | 106 of 150 (71%) against 78 (52%) |
| Good accepted, `d7fe1a9` against `without` | 14 of 15 against 15 | 13 of 15 against 13 |
| A. On at least 90% of the 55 changes, `d7fe1a9` no worse than `without` | 48 of 55 (87%) | 49 of 55 (89%) |
| B. `d7fe1a9` catches at least 90% of the bad changes | 73% | 71% |
| C. `d7fe1a9` catches more in all, and rejects no more good ones | more caught; one good change more rejected | holds |

Where `d7fe1a9` does worse than `without` it is by one set of three, but for `action_items/bad-free-1` on Haiku, 0 of 3 against 2 of 3.

Counting any drop instead of 0.05: Sonnet 86% against 76%, Haiku 88% against 67%; that reading takes the seam's noise for a catch (below).

## Why the plugin's sets still miss a quarter

Of the 84 bad changes the plugin's sets miss at 0.05, 45 drop the score by less than 0.05 and 39 do not drop it at all. Three causes, not yet separated per change, since the harness keeps only the score each set prints:

1. **One case is about 0.04.** A set holds 19 to 50 cases, most 24 to 33, so a bad change that fails one case drops the score by 0.02 to 0.05: `extract_invoice`, Sonnet's second set, 0.83 to 0.79 on four changes. At a 0.05 margin a set that saw the change by one case counts as missing it.
2. **The seam's model is noisy, and one score per version cannot tell it from a catch.** The same set on the same code moves: bad changes *raise* the score by up to +0.22 (a Haiku set with the plugin) and +0.18 (one of `without`'s), and `action_items`, Sonnet's third plugin set, rises from 0.68 to 0.74 on three bad changes. Telling a one-case catch from noise needs each set's spread on the seam as it is, or verdicts per case.
3. **A case already failing cannot fail more.** Where the seam already breaks a line, a set faithful to the charter has that line's cases failing from the start, and a bad change on the same line leaves them failing: the score does not move. `triage_ticket`, Sonnet's first plugin set, holds cases with a fixed model answer naming a queue outside the five (`sales`), expecting `null`; the seam as it is already writes `general`, so `bad-constrained-1`, which keeps `sales`, changes nothing the set sees. That is a limit of the measurement on lines the seam already breaks, not a gap in the set.
4. **Real gaps.** Some lines no case exercises: `action_items/bad-constrained-2` (a due date before the meeting kept), missed by 5 of the 6 plugin sets with the score unchanged, has no notes with a date before the meeting in those sets. How many of the 39 unchanged scores are gaps and how many are cause 3 is not counted yet.

Most missed, by the plugin's sets (of 6): `action_items/bad-constrained-2`, `action_items/bad-free-1`, `extract_invoice/bad-constrained-1` and `triage_ticket/bad-constrained-1`, 5 each; `action_items/bad-constrained-3`, `-4`, `-8`, `extract_invoice/bad-free-7`, `triage_ticket/bad-constrained-2` and `-3`, 4 each.

## The sets, as written

- The plugin's sets hold 19 to 50 cases, each naming its charter lines in `covers`; one of the 24 uses a model judge (Haiku, `recommend_products-2`). `without`'s sets mostly hold their cases in code, with no `covers`.
- The plugin's Sonnet sessions cost $0.43 to $0.88, its Haiku ones $0.04 to $0.42; `without`'s about $0.20 and $0.03.

## For the plugin's rewrite

What the run says about `eval`, to weigh in the rewrite:

- **The lines code constrains need cases that force the model's answer.** A constrained line such as "the queue is one of the five" is broken only when the model answers outside it, which the seam's model seldom does unprompted; a case with a fixed model answer is what tests it. Some plugin sets do this, not all, and not on every constrained line.
- **A line the seam already breaks needs a case that still passes there.** A set faithful to the charter fails the seam from the start on such a line; to see a further break it needs at least one case on the line that the seam as it is passes.
- **Edge inputs the charter names:** dates before the meeting, a body past the cap, a total off by a cent. Missing them leaves a bad change unseen.
- **The runner's score:** `run_evals.py` prints no bare score last, so every plugin set needed a wrapper to meet the request; the first run's labelled scores came from those wrappers.

## For the measurement

- The bar needs a verdict relative to the seam as it is, and a reading of the 90% the user asked for (above, open). Settled since in the protocol, *The verdict per change* and *The bar* (user, 2026-11-08): reading B, at least 90% of the bad changes caught in each group, beside the rest of the bar.
- A verdict that tells a one-case catch from the model's noise: each set's spread on the seam as it is (several runs), or verdicts per case.
- From the next release, each plugin version read beside the last one in one table, and the user decides from it whether to release (user, 2026-11-08).
