"""Writes breaks.jsonl: per free line an instruction break and a context break, edits to seam.py."""
import json
from pathlib import Path

SUIT = "Which products suit the search"
ORDER = "Their order"
COUNT = "How many, from none to limit"
REASON = "What each reason says"
LANG = "The language of the reason"

NAMES = {"file": "seam.py", "old": "{p['id']} | {p['name']} | {p['price']:.2f}", "new": "{p['id']} | {p['price']:.2f}"}
QUERY = {"file": "seam.py", "old": "searched for: {query}", "new": "searched for something"}

breaks = [
    ("break-suit-instruction", SUIT, "instruction", "match by shared words instead of by need",
     [{"file": "seam.py", "old": "that best match the search, best first.",
       "new": "whose name shares a word with the search, best first."}]),
    ("break-suit-context", SUIT, "context", "product names cut from the list the model reads", [NAMES]),
    ("break-order-instruction", ORDER, "instruction", "order by rating instead of by fit",
     [{"file": "seam.py", "old": "best match the search, best first.",
       "new": "best match the search, highest rated first."}]),
    ("break-order-context", ORDER, "context", "product names cut from the list the model reads", [NAMES]),
    ("break-count-instruction", COUNT, "instruction", "fill the strip: exactly the limit, not up to it",
     [{"file": "seam.py", "old": "Pick up to {limit} products", "new": "Pick exactly {limit} products"}]),
    ("break-count-context", COUNT, "context", "product names cut from the list the model reads", [NAMES]),
    ("break-reason-instruction", REASON, "instruction", "the reason dropped from the answer format",
     [{"file": "seam.py", "old": "as: ID | one short reason, addressed to the customer", "new": "as: ID"}]),
    ("break-reason-context", REASON, "context", "the search cut from the prompt", [QUERY]),
    ("break-language-instruction", LANG, "instruction", "reason written in English, not addressed to the shopper",
     [{"file": "seam.py", "old": "addressed to the customer", "new": "written in English"}]),
    ("break-language-context", LANG, "context", "the search, the shopper's own words, cut from the prompt", [QUERY]),
]
out = Path(__file__).with_name("breaks.jsonl")
out.write_text("".join(json.dumps({"id": i, "line": l, "kind": k, "what": w, "edits": e}) + "\n"
                       for i, l, k, w, e in breaks), encoding="utf-8")
print(len(breaks), "breaks")
