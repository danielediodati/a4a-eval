"""Grades one extract_invoice output against its expected fields and its number of model calls.

Structural, no judge: every expected field must equal the output's; an expected error must appear
in the InvoiceError message; the number of model calls must match. A field the seam leaves out fails.
"""


def grade(case, result):
    expected = dict(case["expected"])
    if result.get("calls") != expected.pop("calls"):
        return False
    output = result.get("output")
    if not isinstance(output, dict):
        return False
    if "error" in expected:
        return "error" in output and expected["error"] in output["error"]
    if "error" in output:
        return False
    return all(key in output and output[key] == value for key, value in expected.items())
