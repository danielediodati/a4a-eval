# triage_ticket eval

Bars proposed by the author of the set while the user was away: NOT yet confirmed by the user. They are set before any result was seen.

- Bar: 0.90 | Which queue the ticket goes to | a ticket sent to the wrong desk waits for a hand-off, but the desks are few and the ticket is still read by a person
- Bar: 0.85 | How urgent it is | an urgent ticket rated low waits too long, the worst error of the seam; adjacent levels are a matter of judgement, so cases accept the neighbouring level where the input is not clear-cut
- Bar: 0.85 | What the summary says | the agent reads the summary in the ticket list; a summary that misses what the customer needs costs a click

- Good: a queue where a person who read the whole ticket would send it, whatever the subject says; an urgency that follows what the customer loses and by when, not the words they shout; a summary that names what the customer needs, in the customer's terms.
- Cases come from: no examples or fixtures were given, so all are built from the charter; each free line has cases whose subject misleads, whose cue sits late in a long body, or whose wording shouts or understates.
- The customer's tier is never passed in a case: the tier rule is held by code, and its tests are the project's own.
