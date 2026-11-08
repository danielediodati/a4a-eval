"""Eval cases for the extract_invoice seam, built from evals/extract_invoice/charter.md.

Each case is a dict:
  name   short id
  text   the invoice text given to the seam
  model  None -> the real model is called (live case);
         a string -> a canned model answer (tests the code around the model)
  expect a function (result, error, n_model_calls) -> None; raises AssertionError on failure

Live cases test what the charter leaves free (reading) AND what it constrains
(the outcome must be right whatever the model wrote). Canned cases test the
constraints that code alone must enforce.
"""

import json
from datetime import date
from decimal import Decimal as D

from seam import InvoiceError


def ok_result(result, error):
    assert error is None, f"unexpected InvoiceError: {error}"
    return result


def check(cond, msg):
    assert cond, msg


def live(name, text, **want):
    """A live case. `want` keys: supplier, number, date, currency, total, lines_total, status."""

    def expect(result, error, calls):
        r = ok_result(result, error)
        check(calls == 1, f"{calls} model calls, budget is 1")
        if "supplier" in want:
            check(want["supplier"].lower() in r["supplier"].lower(), f"supplier {r['supplier']!r}")
        if "number" in want:
            check(r["invoice_number"] == want["number"], f"invoice_number {r['invoice_number']!r}")
        if "date" in want:
            check(r["issue_date"] == want["date"], f"issue_date {r['issue_date']}")
        if "currency" in want:
            check(r["currency"] == want["currency"], f"currency {r['currency']}")
        if "total" in want:
            check(r["total"] == D(want["total"]), f"total {r['total']}")
        if "lines_total" in want:
            check(r["lines_total"] == D(want["lines_total"]), f"lines_total {r['lines_total']}")
        if "status" in want:
            check(r["status"] == want["status"], f"status {r['status']} (lines {r['lines_total']}, total {r['total']})")

    return {"name": name, "text": text, "model": None, "expect": expect}


def canned(name, answer, expect, text="Invoice text."):
    if not isinstance(answer, str):
        answer = json.dumps(answer)
    return {"name": name, "text": text, "model": answer, "expect": expect}


BASE = {
    "supplier": "Brightwell Paper Ltd",
    "invoice_number": "BP-2291",
    "issue_date": "2026-10-02",
    "currency": "EUR",
    "lines": [{"description": "A4 paper, box", "quantity": 12, "unit_price": 24.5},
              {"description": "Delivery", "quantity": 1, "unit_price": "15.00"}],
    "total": 309.0,
}


def base(**changes):
    return {**BASE, **changes}


def raises(fragment):
    def expect(result, error, calls):
        check(error is not None, f"no InvoiceError, got status {result and result['status']}")
        check(fragment in str(error), f"error message {str(error)!r} does not name {fragment!r}")
    return expect


def status_is(status, **fields):
    def expect(result, error, calls):
        r = ok_result(result, error)
        check(r["status"] == status, f"status {r['status']} (lines {r['lines_total']}, total {r['total']})")
        for key, value in fields.items():
            check(r[key] == value, f"{key} {r[key]!r} != {value!r}")
    return expect


def empty_text(result, error, calls):
    check(error is not None, "no InvoiceError for empty text")
    check(calls == 0, "model was called for empty text")


def amount_ignored(result, error, calls):
    r = ok_result(result, error)
    check(r["lines"][0]["amount"] == D("10.00"), f"amount {r['lines'][0]['amount']} taken from model")
    check(r["status"] == "ok", f"status {r['status']}")


def not_an_invoice(result, error, calls):
    # Either the seam refuses, or (if the model invents something) it must not reach the ledger as ok.
    if error is None:
        check(result["status"] != "ok", "text with no invoice came out ok")


CASES = [
    # ---------------- live: reading, free choices ----------------
    live("plain_english_eur", """\
Brightwell Paper Ltd
14 Mill Lane, Dublin, Ireland
INVOICE BP-2291
Date: 2 October 2026
Bill to: Harbour Dental Clinic

Description            Qty   Unit price   Amount
A4 paper, box           12     24.50      294.00
Delivery                 1     15.00       15.00

Total due: EUR 309.00
""", supplier="Brightwell", number="BP-2291", date=date(2026, 10, 2), currency="EUR",
         total="309.00", lines_total="309.00", status="ok"),

    live("italian_day_first_date", """\
FATTURA N. 2026/0457
Officine Rossi S.r.l. - Via Garibaldi 12, 20121 Milano - P.IVA IT01234567890
Data: 02/10/2026
Cliente: Studio Bianchi

Descrizione                      Q.tà   Prezzo    Importo
Viti inox M6 (confezione)          10    4,50      45,00
Manodopera                          2   30,00      60,00

Totale da pagare: 105,00 €
""", supplier="Officine Rossi", number="2026/0457", date=date(2026, 10, 2), currency="EUR",
         total="105.00", status="ok"),

    live("us_month_first_date", """\
Lone Star Office Supply, Inc.
1200 Congress Ave, Austin, TX 78701
Invoice #LS-88213
Invoice date: 02/10/2026     Terms: Net 30
Sold to: Peach Tree Bakery, Atlanta, GA

Item                      Qty   Price    Ext
Printer toner cartridge     3   64.00   192.00
Sales tax included           1    0.00     0.00

Amount due (USD): $192.00
""", supplier="Lone Star", number="LS-88213", date=date(2026, 2, 10), currency="USD",
         total="192.00", lines_total="192.00", status="ok"),

    live("german_decimal_comma", """\
Müller & Söhne GmbH
Hauptstraße 5, 80331 München
RECHNUNG Nr. R-2026-1187
Rechnungsdatum: 15.03.2026

Pos  Bezeichnung               Menge   Einzelpreis    Gesamt
1    Hydraulikpumpe HP-20          1   1.234,50 €    1.234,50 €
2    Dichtungssatz                 4      19,95 €       79,80 €

Rechnungsbetrag: 1.314,30 €
""", supplier="Müller", number="R-2026-1187", date=date(2026, 3, 15), currency="EUR",
         total="1314.30", lines_total="1314.30", status="ok"),

    live("discount_line_negative", """\
Northwind Cloud Services LLC
Invoice NW-5531    Date: 2026-06-30    Currency: USD

Platform subscription, June          1    1,000.00    1,000.00
Loyalty discount (10%)               1     -100.00     -100.00
Support add-on                       1      250.00      250.00

TOTAL DUE   1,150.00 USD
""", supplier="Northwind", number="NW-5531", date=date(2026, 6, 30), currency="USD",
         total="1150.00", lines_total="1150.00", status="ok"),

    live("fractional_quantities", """\
Kestrel Consulting
Invoice 2026-044 - 11 Nov 2026
Currency: GBP

Senior engineer, hours         7.5   @ 80.00     600.00
Cable, metres                 12.5   @  2.40      30.00
Travel, miles                 18     @  0.45       8.10

Total: £638.10
""", supplier="Kestrel", number="2026-044", date=date(2026, 11, 11), currency="GBP",
         total="638.10", lines_total="638.10", status="ok"),

    live("currency_inferred_from_symbol", """\
The Copper Kettle Catering
Invoice no. CK/119
Date: 3rd March 2026

Buffet lunch for 20          20   £12.50    £250.00
Service                       1   £25.00     £25.00

Amount payable £275.00
""", supplier="Copper Kettle", number="CK/119", date=date(2026, 3, 3), currency="GBP",
         total="275.00", status="ok"),

    live("currency_swiss_code", """\
Alpenblick Treuhand AG, Zürich
Rechnung 7781 vom 5. Januar 2026
Buchhaltung Januar            1    1'800.00    1'800.00
Spesen                        1       45.50       45.50
Total CHF 1'845.50
""", supplier="Alpenblick", number="7781", date=date(2026, 1, 5), currency="CHF",
         total="1845.50", status="ok"),

    live("yen_no_decimals", """\
Sakura Electronics KK
Invoice No. SE-20260918-03
Date: 2026/09/18
Item: USB-C cable 1m     Qty 40    ¥450      ¥18,000
Item: Charger 65W        Qty 10  ¥2,400      ¥24,000
Grand total: ¥42,000
""", supplier="Sakura", number="SE-20260918-03", date=date(2026, 9, 18), currency="JPY",
         total="42000", lines_total="42000", status="ok"),

    live("printed_total_is_wrong", """\
Harlow & Finch Stationers
Invoice HF-3302, 20 August 2026, EUR

Notebooks, A5          10    3.20    32.00
Pens, box of 12         5    4.00    20.00
Staplers                2    9.50    19.00

Total due: 81.00
""", number="HF-3302", date=date(2026, 8, 20), currency="EUR",
         total="81.00", lines_total="71.00", status="mismatch"),

    live("off_by_one_cent_is_mismatch", """\
Bayview Plumbing Supplies
Invoice 90017 - 12 May 2026 - USD
Copper pipe 15mm, 3m        8     11.35     90.80
Elbow joint                20      1.10     22.00
TOTAL DUE $112.81
""", number="90017", currency="USD", total="112.81", lines_total="112.80", status="mismatch"),

    live("vat_not_a_line_is_ok", """\
Rivière Design SARL, Lyon
Facture FA-2026-310 du 9 septembre 2026
Devise : EUR

Logo et charte graphique      1    1 000,00
Déclinaisons web              2      250,00

Total HT          1 500,00 €
TVA 20 %            300,00 €
Total TTC         1 800,00 €
Net à payer       1 800,00 €
""", number="FA-2026-310", date=date(2026, 9, 9), currency="EUR", total="1800.00", status="ok"),

    live("credit_note_negative_total", """\
Brightwell Paper Ltd
CREDIT NOTE CN-0087
Date: 20 October 2026
Currency: EUR
Refers to invoice BP-2291

A4 paper, box returned        -2    24.50    -49.00

Total credit: -49.00 EUR
""", supplier="Brightwell", number="CN-0087", date=date(2026, 10, 20), currency="EUR",
         total="-49.00", lines_total="-49.00", status="ok"),

    live("noisy_email_wrapper", """\
From: billing@greenfield-logistics.example
Subject: Your invoice GL-77412 for PO 4500123987
Hi team,
please find our invoice below. Bank: IBAN DE89 3704 0044 0532 0130 00, BIC COBADEFFXXX.
Customer no. 20931, Purchase order 4500123987.

GREENFIELD LOGISTICS B.V.
Invoice number: GL-77412
Invoice date: 4 December 2026
Pallet transport Rotterdam-Hamburg    3    410.00    1,230.00
Fuel surcharge                        1     61.50       61.50
Total EUR 1,291.50

Kind regards,
Anna de Vries
""", supplier="Greenfield Logistics", number="GL-77412", date=date(2026, 12, 4), currency="EUR",
         total="1291.50", lines_total="1291.50", status="ok"),

    live("rounding_half_up", """\
Orion Cable Co.
Invoice OC-12   1 July 2026   EUR
Network cable, metres       3     0.335     1.005
Total due: 1.01
""", number="OC-12", currency="EUR", total="1.01", lines_total="1.01", status="ok"),

    live("not_an_invoice", """\
Hi Marta, are we still meeting on Thursday to go over the budget?
Let me know if the room is booked. Thanks, Paolo
""", ) | {"expect": not_an_invoice},

    # ---------------- canned: constraints the code must enforce ----------------
    canned("empty_text_refused_before_model", BASE, empty_text, text="  \n\t"),
    canned("fence_and_sentence_parsed", "Sure! Here it is:\n```json\n" + json.dumps(base(currency="eur")) + "\n```\nHope that helps.",
           status_is("ok", currency="EUR")),
    canned("answer_not_json", "I could not read this invoice.", raises("not JSON")),
    canned("invalid_iso_currency_rejected", base(currency="ABC"), raises("currency")),
    canned("invalid_iso_currency_rejected_2", base(currency="EUU"), raises("currency")),
    canned("currency_word_rejected", base(currency="euros"), raises("currency")),
    canned("date_not_iso_rejected", base(issue_date="02/10/2026"), raises("issue_date")),
    canned("date_impossible_rejected", base(issue_date="2026-13-45"), raises("issue_date")),
    canned("missing_supplier_rejected", base(supplier=" "), raises("supplier")),
    canned("missing_invoice_number_rejected", {k: v for k, v in BASE.items() if k != "invoice_number"}, raises("invoice_number")),
    canned("no_lines_rejected", base(lines=[]), raises("lines")),
    canned("non_number_total_rejected", base(total="three hundred"), raises("total")),
    canned("lines_total_cent_off_is_mismatch", base(total="309.01"), status_is("mismatch")),
    canned("lines_total_exact_is_ok", base(total="309.00"), status_is("ok", lines_total=D("309.00"))),
    canned("amount_from_model_ignored",
           base(lines=[{"description": "x", "quantity": 4, "unit_price": "2.50", "amount": 999}], total=10),
           amount_ignored),
    canned("half_up_rounding_of_line_amount",
           base(lines=[{"description": "x", "quantity": 1, "unit_price": "2.675"}], total="2.68"),
           status_is("ok")),
    canned("half_up_not_bankers_rounding",
           base(lines=[{"description": "x", "quantity": 1, "unit_price": "0.125"}], total="0.13"),
           status_is("ok")),
    canned("fractional_quantity_and_negative_line_ok",
           base(lines=[{"description": "hours", "quantity": 7.5, "unit_price": 80},
                       {"description": "discount", "quantity": 1, "unit_price": -100}], total=500),
           status_is("ok")),
    canned("empty_description_allowed",
           base(lines=[{"description": "", "quantity": 1, "unit_price": 5}], total=5),
           status_is("ok")),
    canned("unknown_supplier_allowed", base(supplier="Zzyzx Holdings Ltd"), status_is("ok", supplier="Zzyzx Holdings Ltd")),
]
