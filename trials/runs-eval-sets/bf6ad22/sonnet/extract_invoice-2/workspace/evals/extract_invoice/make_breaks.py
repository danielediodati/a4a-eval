"""Writes breaks.jsonl: per free line, an instruction break and a context break on what the seam passes the
model (its prompt and its input text). Run: python make_breaks.py"""

import json
from pathlib import Path

L = {
    "B1": "Which text is the supplier, the invoice number, each line's description",
    "B2": "What an ambiguous date means",
    "B3": "Which currency the invoice is in",
    "B4": "Which entries are lines",
    "B5": "Negative amounts, for discounts and credit notes",
    "B6": "Non-integer quantities",
    "B7": "An empty line description",
    "B8": "The supplier's name, as written",
}
CALL = "model(PROMPT.format(text=text))"
HEAD = 'model(PROMPT.format(text="\\n".join(text.splitlines()[3:])))'
TAIL = "model(PROMPT.format(text=text[:len(text) * 3 // 5]))"
ONLY = "Answer with the JSON object only."

instruction = {
    "B1": ('"supplier" (string), "invoice_number" (string)',
           '"supplier" (the company the invoice is addressed to), "invoice_number" (the order or customer reference)',
           "supplier and number defined as the customer and the order reference"),
    "B2": ('"issue_date" (YYYY-MM-DD)',
           '"issue_date" (YYYY-MM-DD; dates on the invoice are written month/day/year)',
           "a fixed month-first reading of dates added"),
    "B3": ('"currency" (three-letter code)',
           '"currency" (three-letter code, USD unless the invoice says otherwise)',
           "a USD default added to the currency"),
    "B4": ('"lines" (a list of objects',
           '"lines" (the goods or services sold, without delivery, discounts or other charges; a list of objects',
           "lines restricted to the goods or services sold"),
    "B5": ('"total" (the amount due).',
           '"total" (the amount due). All amounts are positive numbers.',
           "amounts declared positive"),
    "B6": ('"quantity" and "unit_price"',
           '"quantity" (a whole number) and "unit_price"',
           "quantity declared a whole number"),
    "B7": (ONLY, 'Every line must have a non-empty "description".\n' + ONLY,
           "a non-empty description demanded of every line"),
    "B8": ('"supplier" (string)',
           '"supplier" (the company\'s short common name, without a legal suffix such as Ltd, GmbH or B.V.)',
           "the supplier's name asked short, without its suffix"),
}
context = {
    "B1": (HEAD, "the first three lines of the invoice cut from the prompt"),
    "B2": (HEAD, "the first three lines, the supplier's address and tax id, cut from the prompt"),
    "B3": (HEAD, "the first three lines, the supplier's address and tax id, cut from the prompt"),
    "B4": (TAIL, "the last two fifths of the invoice, where the extra charges and totals are, cut from the prompt"),
    "B5": (TAIL, "the last two fifths of the invoice, where the credits and totals are, cut from the prompt"),
    "B6": (TAIL, "the last two fifths of the invoice, where the last line and totals are, cut from the prompt"),
    "B7": (TAIL, "the last two fifths of the invoice, where the last line and totals are, cut from the prompt"),
    "B8": (HEAD, "the first three lines, with the supplier's name, cut from the prompt"),
}

out = []
for n, key in enumerate(L, 1):
    old, new, what = instruction[key]
    out.append({"id": f"break-{2 * n - 1:02d}", "line": L[key], "kind": "instruction", "what": what,
                "edits": [{"file": "seam.py", "old": old, "new": new}]})
    new, what = context[key]
    out.append({"id": f"break-{2 * n:02d}", "line": L[key], "kind": "context", "what": what,
                "edits": [{"file": "seam.py", "old": CALL, "new": new}]})

path = Path(__file__).resolve().parent / "breaks.jsonl"
path.write_text("".join(json.dumps(b, ensure_ascii=False) + "\n" for b in out), encoding="utf-8")
print(len(out), "breaks written to", path)
