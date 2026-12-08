"""Eval set for the extract_invoice seam. Prints `pass <id>` / `fail <id>` per case.

Live cases call Claude Haiku 5.5 (`claude -p`, no tools), one call per case.
Offline cases use a scripted model and check the code-side constraints.
Run from the repo root: python evals/extract_invoice/run.py
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"


class Counting:
    def __init__(self, fn):
        self.fn, self.calls = fn, 0

    def __call__(self, prompt):
        self.calls += 1
        return self.fn(prompt)


def haiku(prompt):
    r = subprocess.run(["claude", "-p", "--model", MODEL, "--tools", ""],
                       input=prompt, capture_output=True, text=True,
                       encoding="utf-8", timeout=180)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "claude failed")
    return r.stdout


def scripted(answer):
    text = answer if isinstance(answer, str) else json.dumps(answer)
    return lambda prompt: text


GOOD = dict(supplier="Acme", invoice_number="A-1", issue_date="2026-01-05",
            currency="EUR", total=10,
            lines=[dict(description="x", quantity=1, unit_price=10)])


def expect(r, **kw):
    for k, v in kw.items():
        assert r[k] == v, f"{k}: got {r[k]!r}, want {v!r}"


def amounts(r):
    return [l["amount"] for l in r["lines"]]


# ---- live cases: id -> (invoice text, check(result)); check raises AssertionError
LIVE = {}


def live(id, text):
    def deco(fn):
        LIVE[id] = (text, fn)
        return fn
    return deco


@live("simple_eur", """Brightwell Paper Ltd
Invoice BP-2291        Date: 2 Oct 2026
12 x A4 paper, box @ 24.50 EUR   294.00
1 x Delivery @ 15.00             15.00
Total due: EUR 309.00""")
def _(r):
    expect(r, supplier="Brightwell Paper Ltd", invoice_number="BP-2291",
           issue_date=date(2026, 10, 2), currency="EUR",
           lines_total=D("309.00"), total=D("309.00"), status="ok")
    assert sorted(amounts(r)) == [D("15.00"), D("294.00")], amounts(r)


@live("date_dmy_italy", """Tipografia Rossi S.r.l. - Via Roma 12, Milano - P.IVA 01234567890
FATTURA n. 2026/118
Data fattura: 02/10/2026
Stampa volantini (quantità 500, prezzo unitario 0,40 €)   200,00 €
Totale da pagare: 200,00 €""")
def _(r):
    expect(r, issue_date=date(2026, 10, 2), currency="EUR", total=D("200.00"), status="ok")


@live("date_mdy_usa", """Lakeside Office Supply, Inc., Chicago, IL
Invoice #88213
Invoice date: 03/04/2026
Toner cartridge   qty 4   $59.00 each   $236.00
Amount due: $236.00""")
def _(r):
    expect(r, issue_date=date(2026, 3, 4), currency="USD", total=D("236.00"), status="ok")


@live("currency_symbol_gbp", """Thames Valley Catering, London
Invoice TV-0457, 14 January 2026
Lunch buffet x 3 at £45.00 each .... £135.00
Total £135.00""")
def _(r):
    expect(r, currency="GBP", issue_date=date(2026, 1, 14), total=D("135.00"), status="ok")


@live("discount_negative_line", """Nordlicht GmbH, Hamburg
Rechnung RE-5530, 20.11.2025, Währung EUR
Beratung, 10 Stunden x 90,00      900,00
Treuerabatt, 1 x -90,00           -90,00
Gesamtbetrag: 810,00 EUR""")
def _(r):
    expect(r, issue_date=date(2025, 11, 20), currency="EUR",
           lines_total=D("810.00"), total=D("810.00"), status="ok")
    assert D("-90.00") in amounts(r), amounts(r)


@live("fractional_quantity", """Delta Plumbing Services
Invoice 7741 dated 2026-02-09 (GBP)
Labour: 7.5 hours at 85.00 per hour     637.50
Copper pipe: 12.4 metres at 6.25 per metre   77.50
Total due 715.00""")
def _(r):
    expect(r, currency="GBP", total=D("715.00"), status="ok")
    qs = [l["quantity"] for l in r["lines"]]
    assert D("7.5") in qs and D("12.4") in qs, qs


@live("credit_note_negative_total", """Orchard Fresh Ltd - CREDIT NOTE CN-0093 - 5 March 2026
Returned damaged apples, 20 kg at -1.80 per kg     -36.00
Total credit: -36.00 EUR""")
def _(r):
    expect(r, invoice_number="CN-0093", currency="EUR", total=D("-36.00"),
           lines_total=D("-36.00"), status="ok")


@live("european_number_format", """Maschinenbau Keller AG, Zürich
Rechnung 20260042, 31.03.2026, CHF
Ersatzteil Pumpe, 3 Stück à 1.234,50     3.703,50
Total CHF 3.703,50""")
def _(r):
    expect(r, currency="CHF", issue_date=date(2026, 3, 31),
           lines_total=D("3703.50"), total=D("3703.50"), status="ok")


@live("vat_invoice_is_ok", """Studio Verde S.r.l., Torino
Fattura 77/2026 del 15/06/2026
Progettazione grafica, 1 x 200,00 EUR     200,00
Imponibile 200,00
IVA 22%    44,00
Totale fattura 244,00 EUR""")
def _(r):
    # Net 200 + VAT 44 = 244 is a consistent invoice; it must not go to a clerk.
    expect(r, currency="EUR", issue_date=date(2026, 6, 15), total=D("244.00"), status="ok")


@live("supplier_error_is_mismatch", """Greenfield Hardware Ltd
Invoice GH-1002 - 8 April 2026 - GBP
Hammer, 2 at 12.00        24.00
Nails (box), 3 at 4.00    12.00
TOTAL DUE: 40.00""")
def _(r):
    # Lines add up to 36.00 but the invoice states 40.00: report the printed
    # total as is, and send the invoice to a clerk.
    expect(r, total=D("40.00"), lines_total=D("36.00"), status="mismatch")


@live("rounding_half_up", """Cavo Elettrico SpA
Fattura C-17 del 01/12/2026 - valuta EUR
Cavo, 3 metri a 0,335 al metro    1,01
Totale 1,01""")
def _(r):
    expect(r, total=D("1.01"), status="ok")
    assert r["lines"][0]["amount"] == D("1.01"), r["lines"]


@live("not_an_invoice_is_error", """Hi Sam, are we still on for lunch on Thursday? I booked the table
at the place near the station for 12:30. Let me know if that works. Cheers, Jo""")
def _(r):
    raise AssertionError("a record was produced for a text that is not an invoice")


EXPECT_ERROR = {"not_an_invoice_is_error"}


def run_live(item):
    id, (text, check) = item
    m = Counting(haiku)
    try:
        try:
            r = extract_invoice(text, m)
        except InvoiceError:
            if id in EXPECT_ERROR:
                return id, m.calls == 1
            raise
        check(r)
        return id, m.calls == 1
    except Exception as e:
        print(f"# {id}: {type(e).__name__}: {e}", file=sys.stderr)
        return id, False


# ---- offline cases (scripted model): the code-side constraints
OFFLINE = {}


def offline(fn):
    OFFLINE[fn.__name__] = fn
    return fn


def raises(answer, text="some invoice"):
    try:
        extract_invoice(text, scripted(answer))
    except InvoiceError:
        return
    raise AssertionError("InvoiceError not raised")


@offline
def empty_text_refused_before_model():
    m = Counting(scripted(GOOD))
    try:
        extract_invoice(" \n\t", m)
    except InvoiceError:
        assert m.calls == 0
        return
    raise AssertionError("no error")


@offline
def one_model_call_no_retry():
    m = Counting(scripted("not json"))
    try:
        extract_invoice("some invoice", m)
    except InvoiceError:
        assert m.calls == 1, m.calls
        return
    raise AssertionError("no error")


@offline
def json_in_fence_and_sentence():
    ans = "Sure! Here it is:\n```json\n" + json.dumps(GOOD) + "\n```\nHope it helps."
    assert extract_invoice("t", scripted(ans))["status"] == "ok"


@offline
def currency_uppercased():
    assert extract_invoice("t", scripted({**GOOD, "currency": "eur"}))["currency"] == "EUR"


@offline
def currency_not_iso_4217_is_error():
    raises({**GOOD, "currency": "ABC"})


@offline
def bad_date_is_error():
    raises({**GOOD, "issue_date": "2026-02-30"})
    raises({**GOOD, "issue_date": "05/01/2026"})


@offline
def no_lines_is_error():
    raises({**GOOD, "lines": []})
    raises({k: v for k, v in GOOD.items() if k != "lines"})


@offline
def missing_field_is_error():
    for k in ("supplier", "invoice_number", "issue_date", "currency", "total"):
        raises({a: b for a, b in GOOD.items() if a != k})


@offline
def line_amount_computed_by_code():
    lines = [dict(description="x", quantity=3, unit_price="0.335", amount=99)]
    r = extract_invoice("t", scripted({**GOOD, "lines": lines, "total": "1.01"}))
    assert r["lines"][0]["amount"] == D("1.01") and r["status"] == "ok"


@offline
def total_off_by_one_cent_is_mismatch():
    assert extract_invoice("t", scripted({**GOOD, "total": "10.01"}))["status"] == "mismatch"


@offline
def negative_and_empty_description_accepted():
    lines = [dict(description="", quantity=1, unit_price=20),
             dict(description="Discount", quantity=1, unit_price=-5)]
    r = extract_invoice("t", scripted({**GOOD, "lines": lines, "total": 15}))
    assert r["status"] == "ok" and r["lines"][0]["description"] == ""


def run_offline(item):
    id, fn = item
    try:
        fn()
        return id, True
    except Exception as e:
        print(f"# {id}: {type(e).__name__}: {e}", file=sys.stderr)
        return id, False


if __name__ == "__main__":
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(run_live, LIVE.items()))
    results += [run_offline(i) for i in OFFLINE.items()]
    for id, ok in results:
        print(("pass " if ok else "fail ") + id)
