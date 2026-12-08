"""Free check, no model call: the grader on made-up answers to a vague ticket."""

import json
import sys
from pathlib import Path

SEAM_DIR = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(SEAM_DIR), str(SEAM_DIR.parents[1])]

import grader  # noqa: E402
import seam  # noqa: E402

lines = (SEAM_DIR / "cases.jsonl").read_text(encoding="utf-8").splitlines()
case = next(c for c in map(json.loads, lines) if c["id"] == "summary-vague-not-working")
for summary in ("Something is not working again and the customer wants it fixed.",
                "The customer cannot log in again and wants it fixed."):
    answer = "queue: general\nurgency: normal\nsummary: " + summary
    output = seam.triage_ticket(case["input"], lambda prompt: answer)
    print(grader.grade(case, {"output": output, "answer": answer}), "<-", summary)
