"""Builds breaks.jsonl: small worsenings of what the seam passes the model, one per kind per free line."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "breaks.jsonl"

LINE = {
    "A": "Which text is the supplier, the invoice number, each line's description",
    "B": "What an ambiguous date means",
    "C": "Which currency the invoice is in",
    "D": "Which entries are lines",
    "E": "Negative amounts, for discounts and credit notes",
    "F": "Non-integer quantities",
    "G": "An empty line description",
    "H": "The supplier's name, as written",
}
CALL = 'data = _load_json(model(PROMPT.format(text=text)))'
LINES_KEY = '"lines" (a list of objects with "description",\n"quantity" and "unit_price")'


def call_with(expr):
    return f'data = _load_json(model(PROMPT.format(text={expr})))'


HEAD_CUT = 'text.split("\\n\\n", 1)[-1]'
records = []


def brk(bid, line, kind, what, *edits):
    records.append({"id": bid, "line": LINE[line], "kind": kind, "what": what,
                    "edits": [{"file": "seam.py", "old": o, "new": n} for o, n in edits]})


def none(line, why):
    records.append({"line": LINE[line], "kind": "context", "none": why})


brk("break-A-instr", "A", "instruction",
    "supplier and invoice number read as the first company and first reference in the text; the description key dropped",
    ('"supplier" (string), "invoice_number" (string)',
     '"supplier" (the first company named in the text), "invoice_number" (the first reference number in the text)'),
    (LINES_KEY, '"lines" (a list of objects with\n"quantity" and "unit_price")'))
brk("break-A-ctx", "A", "context", "the second half of the invoice text left out",
    (CALL, call_with("text[:len(text) // 2]")))

brk("break-B-instr", "B", "instruction", "a fixed month/day/year rule added to the date instruction",
    ('"issue_date" (YYYY-MM-DD),', '"issue_date" (YYYY-MM-DD; dates in the invoice are written month/day/year),'))
brk("break-B-ctx", "B", "context", "the letterhead (the supplier's country and language) cut from the text",
    (CALL, call_with(HEAD_CUT)))

brk("break-C-instr", "C", "instruction", 'a default of "USD" added to the currency instruction',
    ('"currency" (three-letter code)', '"currency" (three-letter code, "USD" unless the invoice says otherwise)'))
brk("break-C-ctx", "C", "context", "the letterhead (the supplier's country) cut from the text",
    (CALL, call_with(HEAD_CUT)))

brk("break-D-instr", "D", "instruction", "lines narrowed to the items bought",
    (LINES_KEY, '"lines" (the items bought, a list of objects with "description",\n"quantity" and "unit_price")'))
brk("break-D-ctx", "D", "context", "the delivery, packaging, handling, insurance and surcharge entries cut from the text",
    (CALL, call_with('"\\n".join(l for l in text.splitlines() if not re.search('
                     'r"(?i)deliver|shipping|freight|packag|handling|insurance|surcharge", l))')))

brk("break-E-instr", "E", "instruction", "quantity and unit price declared positive numbers",
    ('"quantity" and "unit_price")', '"quantity" and "unit_price", all positive numbers)'))
brk("break-E-ctx", "E", "context", "the entries with a negative amount cut from the text",
    (CALL, call_with('"\\n".join(l for l in text.splitlines() if not re.search('
                     'r"-\\s?\\d[\\d.,]*[.,]\\d\\d\\b|\\(\\d[\\d.,]*[.,]\\d\\d\\)|\\d,\\d\\d-\\s*$", l))')))

brk("break-F-instr", "F", "instruction", "quantity declared a whole number",
    ('"quantity" and "unit_price")', '"quantity" (a whole number) and "unit_price")'))
none("F", "the seam passes the model the invoice text alone, and the quantities are in it: there is no other "
          "context the line needs, and cutting the quantities cuts the answer itself")

brk("break-G-instr", "G", "instruction", "every line required to carry a description, invented when the invoice gives none",
    ('"lines" (a list of objects with "description",',
     '"lines" (a list of objects with "description" (never empty: if the invoice gives none, write one),'))
none("G", "the seam passes the model the invoice text alone, and the blank description is part of it: there is "
          "no other context the line needs")

brk("break-H-instr", "H", "instruction", "supplier name normalised to Title Case without legal suffix",
    ('"supplier" (string),',
     '"supplier" (the company\'s common name in Title Case, without legal suffixes such as Ltd or GmbH),'))
brk("break-H-ctx", "H", "context", "the letterhead (where the supplier's name is written) cut from the text",
    (CALL, call_with(HEAD_CUT)))

OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
print(len(records), "records")
