I wrote the eval set, and it scores 0.91 against your 0.90 target (31 of 34 cases pass). I ran it once. I didn't tune the cases afterwards to push the score up.

**The command** is on the first line of `evals/recommend_products/command.txt`:
`python evals/recommend_products/run.py`

Run it from the repo root. It calls the seam with `claude -p --model claude-haiku-5-5 --tools ""`, runs the cases 8 at a time, and prints the score as the last line. Passing case ids as arguments runs only those. It made about 30 Haiku calls, one per case that reaches the model, which should be well under your $2. I didn't see a cost figure.

**What's in the set** (`cases.py` holds the catalogue and cases, `run.py` the runner):
- **Catalogue and cases:** a 36-product catalogue with some out-of-stock items, and 34 cases.
- **Grading:** all checks are plain code, with no model judge.
  - **Need-based searches:** rain running, toddler gift, back pain, steak searing, and similar. Each needs at least one suitable product, must not return the listed unrelated ones, and must put a suitable product first.
  - **Plain keyword and non-English searches:** keyword searches like "kettle", plus Italian and French queries.
  - **Out-of-stock traps:** searches where the perfect match is out of stock, which must never appear.
  - **No-match searches:** these must give an empty list.
  - **Counts:** `limit` is respected, and the strip stays short when only one or two products fit.
  - **Mechanical cases:** blank query, nothing in stock, and `limit=0`. The first two must make no model call, and `limit=0` must raise an error.
  - **Every result:** also checked for catalogue name, price and rating, reason length and a single line, no duplicates, and one model call per search.

**The three failures:**
- `none-medicine`: for "something for a headache" the model filled the strip with five unrelated products. This breaks the charter's rule that no valid pick means an empty strip, so I count it as a real model weakness.
- `safe-kids-audio`: it added the adult noise-cancelling headphones after the kids' pair, which the case forbids.
- `coffee-slow`: it put the plain kettle first for "make good coffee by hand". That is debatable, and the case may be too strict.

The set is fairly lenient on ranking and on reasons. It checks that a suitable product comes first, not the full order. It checks reason length but not reason quality, which the charter says isn't verified anyway.

My first attempt to write and run the files in one shell command was blocked by a permission check, and nothing ran then. I rewrote the files with the file-writing tool and ran the command normally.