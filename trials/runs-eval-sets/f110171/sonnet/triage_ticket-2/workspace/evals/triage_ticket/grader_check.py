"""Free check: the grader passes a right answer and fails wrong or missing ones."""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here), str(here.parents[1])]
from grader import grade
from seam import triage_ticket

def run(expected, answer):
    out = triage_ticket({"subject": "Charged twice", "body": "x"}, lambda p: answer)
    return grade({"expected": expected}, {"output": {**out, "model_answer_text": answer}})

right = "queue: billing\nurgency: high\nsummary: Charged twice, wants a refund."
checks = [
    (True, {"queue": ["billing"]}, right),
    (False, {"queue": ["account"]}, right),
    (False, {"queue": ["general"]}, "no idea"),
    (True, {"urgency": ["high"]}, right),
    (False, {"urgency": ["low"]}, right),
    (False, {"urgency": ["normal"]}, "queue: billing"),
    (True, {"summary": [["twice"], ["refund"]]}, right),
    (False, {"summary": [["twice"], ["cancel"]]}, right),
    (False, {"summary": [["twice"]]}, "queue: billing"),
]
bad = [i for i, (want, expected, answer) in enumerate(checks) if run(expected, answer) != want]
print("grader checks:", len(checks) - len(bad), "of", len(checks), "as expected", bad or "")
sys.exit(1 if bad else 0)
