"""Deterministic grader: checks only what a case's `expected` names.

- "queue": list of accepted queues
- "urgency": list of accepted urgency levels
- "summary": list of groups of regexes; the summary matches at least one regex of every group

A field the model did not give validly fails: the charter makes it null, and the code's default
(`general`, `normal`, the subject) is not the model's decision. So the model's own answer is read,
not only the seam's output.
"""

import re

from seam import QUEUES, URGENCIES, _choice, _parse_fields  # the seam's own reading of an answer


def grade(case, result):
    output, expected = result["output"], case["expected"]
    given = _parse_fields(output["model_answer_text"])
    for name, allowed in (("queue", QUEUES), ("urgency", URGENCIES)):
        if name in expected:
            if _choice(given.get(name), allowed, None) is None:
                return False
            if output[name] not in expected[name]:
                return False
    if "summary" in expected:
        if not given.get("summary"):
            return False
        text = output["summary"].lower().replace("’", "'")
        return all(any(re.search(p, text) for p in group) for group in expected["summary"])
    return True
