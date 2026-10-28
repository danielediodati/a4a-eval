# The set reads drift against `without`, and stops paired with it

Status: ready-for-agent
Blocked by: nothing

## What it produces

The set's reading as the spec says, from judged runs on disk, a commit's and `without`'s read by the same code: per group, drift runs over runs; the core's brake against `without`'s first runs of the core's cases; the extended set holding when each group's drift rate is below `without`'s, and no higher than the last release's when the protocol names one; the free new-seam check on the diff; per case and agent, the stops added and gained against `without`'s, summed per group, never read by the bars; the user's corrections per run and per measure; the results table with drifts and stops beside `without`'s and the last release's.

## Done when

- Tests with judged runs in a temporary folder show: a commit below `without` in each group ships; one group at or above does not; the brake stops the set; a correction replaces the judge's field; a model call added with no new charter reads as drift; a verdict missing the drift field is not read; a shared stop adds nothing, an added one counts, a gained one counts; stops never change the verdict.
- No paid call has been made.
