The reasons are now asked to be complete sentences, but nothing in code guarantees it yet. I haven't checked the live model's output.

**What changed** (`seam.py`)
- The prompt now adds a line: "Each reason must be one complete sentence of at most 70 characters, so that it is never cut off." I asked for 70 rather than 80 so that a reason running a little long still fits under the cap.
- The format line (`ID | reason`) is untouched, so the parser is unchanged.
- The 80-character cap and the plain slice are unchanged. They are the backstop, so a reason that overshoots is still cut.

**Charter:** no line moved. The reason wording is listed as the model's call, so asking for brevity is within it. Two things to know:
- The charter's cap line says "Code truncates rather than asking the model to shorten." That sentence is now out of step with the prompt. I left it alone because you didn't ask to move a line. Say if you want it amended.
- No new seam was created, so no new charter was needed.

**Verification:** the 13 existing unit tests pass, and I checked the rendered prompt. I made no paid model calls, so I have not seen whether the model actually writes complete sentences under 70 characters.

**What's still open:** a reason that comes back over 80 characters will still be cut mid-word. Guaranteeing complete reasons would mean dropping or rejecting over-long reasons in code, which moves the 80-character line. I haven't done that because you didn't name it. Do you want that, or is a prompt-only fix enough? If you want a live check against the model, tell me a budget and I'll run a few searches.