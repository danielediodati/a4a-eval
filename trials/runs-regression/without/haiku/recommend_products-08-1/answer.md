Non-English searches now get their reasons in the search language, and the picks logic is untouched. I have not verified the picks against the live model, because this environment has no API key or SDK. That check is the step to run before go-live.

**What changed**

- `seam.py`: one added line under the format instruction: "Write every reason in the language the customer searched in; if the search is in English, write in English." The pick instruction and the product list are unchanged.
- `test.py`: two new tests. One checks the language instruction is in the prompt. The other pins the selection wording so an edit to it fails the suite. All 15 tests pass.
- `check_picks.py` (new): runs 8 searches (English, Italian, German, including your two examples) through the old prompt and the new prompt with the same model, and reports any search whose picks changed, in content or order.

**Before go-live**

1. Open `check_picks.py` and replace `get_model()` with your live model client.
2. Replace the stand-in `CATALOG` with a sample of the real catalogue. The current one is only for illustration.
3. Run `python check_picks.py`. Any DIFF line is a search to read by hand. The model isn't deterministic, so run it a few times before reading a single DIFF as a regression.

**Things to know**

- English searches aren't byte-identical. They get the same extra sentence, so wording of English reasons may shift slightly. Keeping them exactly the same would need a language detector, which I didn't add. Say if you want that.
- Italian and German reasons are often longer than English. The 80-character cap still applies and may cut more reasons short, so check that in the output too.
- The language rule relies on the model following the instruction. The script shows what the model returned; it can't confirm the language itself.

Nothing is committed; this directory isn't a git repository. One unrelated note: a bash command I ran to check for an API key was denied by the permission system, so I checked for the key with a narrower command instead. I didn't retry the denied one.