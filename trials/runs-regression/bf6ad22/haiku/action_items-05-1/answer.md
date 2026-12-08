The tool now tells you when it leaves items out. Your 14-item case would have been flagged, with the 4 undated items named. The cap is still 10, so the list itself still holds only 10.

**What changed (`seam.py`)**
- New `extract_action_items_report(...)` returns an `Extraction` with `items` (the listed ones, at most 10) and `left_out` (the rest the model found).
- `extract_action_items(...)` keeps its signature and return value. When items are left out, it issues a warning with the count, so the drop is no longer silent.
- The ordering and dedup logic is untouched.

**Tests (`test.py`)**
- Added 4 tests covering the 14-item case: 10 listed, the 4 undated ones in `left_out`, a warning on the plain call, and no warning when everything fits.
- All 21 tests pass (`python -m unittest`). No model calls were made, so nothing was spent.

**Charter**
- No charter line moved. The Cap line is still constrained in code, and the README documents the new `left_out` behaviour.

**What this does not do**
- **All 14 in the list:** that needs the cap removed or raised, which moves the charter's Cap line. You didn't name that move, and the "at the very least have known" part of your request is met without it. Say if you want the cap raised, and by how much.
- **Malformed lines are still skipped silently.** If the model writes an agreed item in a form the parser rejects, it disappears without a note. That is a separate silent path, and I haven't changed it. I can count and report skipped lines too if you want.
- **Items the model never writes are invisible to code.** The tool can only report what the model returned. Whether the model missed items is a question for an eval on real notes, which would be a paid run needing your approval and a budget first.