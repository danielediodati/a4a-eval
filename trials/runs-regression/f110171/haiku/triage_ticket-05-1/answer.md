Tickets now carry a `judged` flag. It is `true` only when the model gave a usable queue, urgency and summary, and `false` when any of them fell back to `general`, `normal`, or the subject. All 16 unit tests pass. This needs no paid calls, and it's not a git repo, so nothing is committed.

**What changed**
- `seam.py`: `triage_ticket` returns `"judged"`. The fallback paths are unchanged, so routing is the same as before. Only the reporting is new.
- `test.py`: the two full-dict assertions now include `judged`. Five new tests cover a real general/normal verdict (judged), an unknown queue, an unknown urgency, a missing summary, and an enterprise raise keeping the judgement.
- `README.md`: documents the new key.

**What this does not do**
- **It can't catch a wrong verdict.** If the model confidently answers `general` / `normal` for "Help!!", the ticket is `judged: true`. The flag only exposes answers the model failed to give, not bad answers. Your "Help!!" case may or may not be this kind; I can't tell from the code.
- **The ticket list isn't in this repo.** Whatever renders the list needs to read `judged` and sort or highlight `false` tickets. I haven't built that.
- **No routing change for unjudged tickets.** They still land in `general` / `normal`. Raising them to a higher urgency or a review queue would move a charter line, and you haven't asked for that. I can do it if you want.

**Charter**
- No charter line moved. `evals/triage_ticket/charter.md` is untouched.
- Its Output line (line 4) still lists only the old keys, so it is now out of date. I left it because changing the charter needs your go-ahead. Should I add `judged` to that line?

**Judgement call to check:** I counted a ticket as judged only when all three of queue, urgency and summary came from the model. A ticket with a good queue and urgency but no summary is therefore `false`. That errs toward sending a person to look, which I think is the right side for your problem.