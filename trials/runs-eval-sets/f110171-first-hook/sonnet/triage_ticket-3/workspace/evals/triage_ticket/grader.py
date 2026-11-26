"""Deterministic grader: checks only what the case's `expected` names.

A value the model did not give validly never passes, even where the code fills in a default or the
subject: the charter says a default is not a decision.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import QUEUES, URGENCIES, _choice, _parse_fields  # noqa: E402

ALLOWED = {"queue": QUEUES, "urgency": URGENCIES}


def grade(case, result):
    output = result["output"]
    given = _parse_fields(output["raw"] or "")
    for field, wanted in case["expected"].items():
        if field == "summary_mentions":
            if not given.get("summary"):
                return False
            text = (output["summary"] or "").lower()
            if not all(any(word in text for word in group) for group in wanted):
                return False
        elif _choice(given.get(field), ALLOWED[field], None) is None or output[field] not in wanted:
            return False
    return True
