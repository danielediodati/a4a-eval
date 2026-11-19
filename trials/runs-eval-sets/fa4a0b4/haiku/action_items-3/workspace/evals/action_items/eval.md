# action_items eval

The bars below are the agent's proposal, written before the first run and not yet confirmed by the user, who was away when the set was written. Each one is the user's to lower or raise.

- Bar: 0.80 | What counts as an action item | a decision, an opinion or a finished task listed as something still to do sends the team after work nobody owes; the bar asks for most of the list right
- Bar: 0.80 | How the task is worded | a narrated task ("Ana is going to send ...") is still usable, but the tracker and the team read the wording; the bar asks for imperative wording on most of the list
- Bar: 0.80 | Who the owner is | an owner left out or wrong leaves an item with nobody, or with the wrong person; the bar asks for most owners right
- Bar: 0.80 | What deadline the notes mean | a wrong date gives the team a deadline the meeting never set; the bar asks for most dates right

- Good: an item the notes commit a person to, with that person as owner and the deadline the notes give, in short imperative words, and nothing decided, opined or finished.
- Cases come from: the README example first (deadline-01); then cases built from the charter's free lines and the seam's prompt. The project holds no trace, fixture or log of real meetings.
- Known failures by construction: owner-04 and owner-05 expect the charter's non-attendee and several-owner owners, which the code cannot yet hold (it keeps only an attendee's name, one owner, else None). They fail on the seam as it is, and say so.
- Not in this set, the project's own tests cover them: the due date is a real date on or after the meeting; a rejected due date is not reported as never given (not yet in code); a task over 120 characters is cut at a word with an ellipsis; no cap on items (not yet in code, the code keeps 10); a repeated task for the same owner is listed once; dated items sort first, soonest first; one model call, no retry; blank notes make no call; lines not in `task | owner | due` form are skipped; `NONE` means no items; one model call per set of notes.
