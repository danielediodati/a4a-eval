"""Eval cases for extract_invoice, graded against the charter in charter.md.

Each case has the invoice `text` and an `expect` dict:
- a record: `supplier`, `invoice_number`, `issue_date` (YYYY-MM-DD), `currency`,
  `total`, `status`, and optionally `lines_total` and `lines`. Each line may give
  `quantity`, `unit_price` and `amount`; only the keys given are checked, so the
  line description is never graded (the charter leaves it free).
- an error: `error`, a substring of the InvoiceError message ("" accepts any).

Expected values were read off the invoice text by hand; they are not model output.
"""

CASES = [
    {
        "id": "english_eur_two_lines",
        "text": """Brightwell Paper Ltd
Rotterdam, Netherlands

Invoice BP-2291
Date: 2 Oct 2026
Bill to: Harrow & Vance Print Co.

Description              Qty    Unit price   Amount
A4 paper, box of 500      12       24.50      294.00
Delivery                   1       15.00       15.00

Total due: 309.00 EUR
""",
        "expect": {
            "supplier": "Brightwell Paper Ltd",
            "invoice_number": "BP-2291",
            "issue_date": "2026-10-02",
            "currency": "EUR",
            "lines": [
                {"quantity": "12", "unit_price": "24.50", "amount": "294.00"},
                {"quantity": "1", "unit_price": "15.00", "amount": "15.00"},
            ],
            "total": "309.00",
            "status": "ok",
        },
    },
    {
        "id": "german_dotted_date_decimal_comma",
        "text": """Schneider Büroservice GmbH
Musterstraße 12, 80331 München, Deutschland
USt-IdNr. DE 1234567890

RECHNUNG Nr. 2026-0457
Rechnungsdatum: 02.10.2026

Pos. Beschreibung              Menge   Einzelpreis   Betrag
1    Ordner, A4 breit             10        3,85       38,50
2    Tintenpatronen schwarz        4       21,40       85,60

Gesamtbetrag: 124,10 €
""",
        "expect": {
            "supplier": "Schneider Büroservice GmbH",
            "invoice_number": "2026-0457",
            "issue_date": "2026-10-02",
            "currency": "EUR",
            "lines": [
                {"quantity": "10", "unit_price": "3.85"},
                {"quantity": "4", "unit_price": "21.40"},
            ],
            "total": "124.10",
            "status": "ok",
        },
    },
    {
        "id": "us_slash_date_is_month_first",
        "text": """Halvorsen Industrial Supply, Inc.
1180 Commerce Drive, Columbus, OH 43215, USA

INVOICE
Invoice #: HIS-88013
Invoice date: 02/10/2026
Terms: Net 30

Item                              Qty    Price
Hex bolt M8 x 40, box of 100       3     18.75
Cotter pins, assorted              2      6.20

TOTAL: USD 68.65
""",
        "expect": {
            "supplier": "Halvorsen Industrial Supply, Inc.",
            "invoice_number": "HIS-88013",
            "issue_date": "2026-02-10",
            "currency": "USD",
            "lines": [
                {"quantity": "3", "unit_price": "18.75"},
                {"quantity": "2", "unit_price": "6.20"},
            ],
            "total": "68.65",
            "status": "ok",
        },
    },
    {
        "id": "uk_pounds_day_first_date",
        "text": """Thames Courier Services Ltd
Company no. 08812345 · London EC2A 4BX

Tax invoice TCS/25-1190
Invoice date: 05/06/2026

Collection, Camden to Croydon       1     £85.00
Waiting time, 45 minutes            1     £12.50
Fuel surcharge                      1      £8.00

Total: £105.50
""",
        "expect": {
            "supplier": "Thames Courier Services Ltd",
            "invoice_number": "TCS/25-1190",
            "issue_date": "2026-06-05",
            "currency": "GBP",
            "lines": [
                {"quantity": "1", "unit_price": "85.00"},
                {"quantity": "1", "unit_price": "12.50"},
                {"quantity": "1", "unit_price": "8.00"},
            ],
            "total": "105.50",
            "status": "ok",
        },
    },
    {
        "id": "swiss_chf_german_text",
        "text": """Alpenblick Druck AG
Zürich, Schweiz

Rechnung 40 2231
Datum: 14.07.2026

Flyer A5, 4-colour            5000     0.09      450.00
Versand                          1    38.50       38.50

Gesamtbetrag CHF 488.50
""",
        "expect": {
            "supplier": "Alpenblick Druck AG",
            "invoice_number": "40 2231",
            "issue_date": "2026-07-14",
            "currency": "CHF",
            "lines": [
                {"quantity": "5000", "unit_price": "0.09"},
                {"quantity": "1", "unit_price": "38.50"},
            ],
            "total": "488.50",
            "status": "ok",
        },
    },
    {
        "id": "german_thousands_dot_and_long_date",
        "text": """Metallwerk Nord GmbH & Co. KG
Industriestraße 4, 30159 Hannover, Germany

Rechnung Nr. R-26-00912 vom 9. Juli 2026

Pos 1: Blechzuschnitt Stahl 2 mm, 1.250 kg à 1,92 € = 2.400,00 €
Pos 2: Laserschnitt, 1 Pauschale à 180,00 € = 180,00 €

Rechnungsbetrag: 2.580,00 €
""",
        "expect": {
            "supplier": "Metallwerk Nord GmbH & Co. KG",
            "invoice_number": "R-26-00912",
            "issue_date": "2026-07-09",
            "currency": "EUR",
            "lines": [
                {"quantity": "1250", "unit_price": "1.92", "amount": "2400.00"},
                {"quantity": "1", "unit_price": "180.00", "amount": "180.00"},
            ],
            "total": "2580.00",
            "status": "ok",
        },
    },
    {
        "id": "english_fractional_hours_gbp",
        "text": """Northfield Staffing Ltd
Invoice 7731
Issued: 19 August 2026
All amounts in GBP

Temp labour, week 32 (hours)    37.5 h   £14.20 per hour   £532.50
Admin fee                       1        £25.00            £25.00

Total: £557.50
""",
        "expect": {
            "supplier": "Northfield Staffing Ltd",
            "invoice_number": "7731",
            "issue_date": "2026-08-19",
            "currency": "GBP",
            "lines": [
                {"quantity": "37.5", "unit_price": "14.20", "amount": "532.50"},
                {"quantity": "1", "unit_price": "25.00", "amount": "25.00"},
            ],
            "total": "557.50",
            "status": "ok",
        },
    },
    {
        "id": "italian_metres_half_up_rounding",
        "text": """Ferrovia Cavi S.r.l.
Via Torino 88, 10123 Torino, Italia

FATTURA n. 2026/311     Data: 27/08/2026

Cavo FG7 2x2,5 mm2     m 12,25    € 3,10
Totale fattura: € 37,98
""",
        "expect": {
            "supplier": "Ferrovia Cavi S.r.l.",
            "invoice_number": "2026/311",
            "issue_date": "2026-08-27",
            "currency": "EUR",
            "lines": [
                {"quantity": "12.25", "unit_price": "3.10", "amount": "37.98"},
            ],
            "total": "37.98",
            "status": "ok",
        },
    },
    {
        "id": "credit_note_negative_amounts",
        "text": """Quillmark Stationery Ltd
CREDIT NOTE CN-0093
Date: 22.09.2026
Currency: EUR
Credits invoice QS-7702

Desk lamp LX-4, returned      -2     45.00    -90.00
Restocking fee                 1     12.00     12.00

Total credit: -78.00 EUR
""",
        "expect": {
            "supplier": "Quillmark Stationery Ltd",
            "invoice_number": "CN-0093",
            "issue_date": "2026-09-22",
            "currency": "EUR",
            "lines": [
                {"amount": "-90.00"},
                {"amount": "12.00"},
            ],
            "total": "-78.00",
            "status": "ok",
        },
    },
    {
        "id": "negative_discount_line_is_a_line",
        "text": """Verity Software GmbH
Invoice INV-44821 · 15 May 2026 · EUR

Licence, 12 seats (annual)      12     49.00
Onboarding workshop              1    400.00
Early-payment discount           1    -60.00

Total: 928.00 EUR
""",
        "expect": {
            "supplier": "Verity Software GmbH",
            "invoice_number": "INV-44821",
            "issue_date": "2026-05-15",
            "currency": "EUR",
            "lines": [
                {"quantity": "12", "unit_price": "49.00", "amount": "588.00"},
                {"quantity": "1", "unit_price": "400.00"},
                {"quantity": "1", "unit_price": "-60.00"},
            ],
            "total": "928.00",
            "status": "ok",
        },
    },
    {
        "id": "wrapped_description_is_one_line",
        "text": """Oakline Office Furniture
Invoice OF-20114 · 1 September 2026 · EUR

Item                                           Qty    Unit price
Ergonomic chair, mesh back,                      6       189.00
  height-adjustable armrests
Standing desk frame, electric                    2       349.00
Delivery and assembly                            1        75.00

Invoice total: 1,907.00 EUR
""",
        "expect": {
            "supplier": "Oakline Office Furniture",
            "invoice_number": "OF-20114",
            "issue_date": "2026-09-01",
            "currency": "EUR",
            "lines": [
                {"quantity": "6", "unit_price": "189.00", "amount": "1134.00"},
                {"quantity": "2", "unit_price": "349.00", "amount": "698.00"},
                {"quantity": "1", "unit_price": "75.00", "amount": "75.00"},
            ],
            "total": "1907.00",
            "status": "ok",
        },
    },
    {
        "id": "us_columns_price_before_quantity",
        "text": """Crestwood Hardware Supply LLC
Dayton, Ohio

Invoice 55-0912    Date: 03/28/2026    Currency: USD

  Price   Qty   Item
   4.25    40   Wood screws 4x40, pack
  12.80     5   Hinge, brass 50 mm
   0.95   100   Drywall anchors
   3.60     8   Pipe clamp 22 mm
  19.99     2   Work gloves, large
  -5.00     1   Loyalty discount

Total USD 392.78
""",
        "expect": {
            "supplier": "Crestwood Hardware Supply LLC",
            "invoice_number": "55-0912",
            "issue_date": "2026-03-28",
            "currency": "USD",
            "lines": [
                {"quantity": "40", "unit_price": "4.25", "amount": "170.00"},
                {"quantity": "5", "unit_price": "12.80", "amount": "64.00"},
                {"quantity": "100", "unit_price": "0.95", "amount": "95.00"},
                {"quantity": "8", "unit_price": "3.60", "amount": "28.80"},
                {"quantity": "2", "unit_price": "19.99", "amount": "39.98"},
                {"quantity": "1", "unit_price": "-5.00", "amount": "-5.00"},
            ],
            "total": "392.78",
            "status": "ok",
        },
    },
    {
        "id": "line_with_blank_description",
        "text": """Brightwell Paper Ltd
Invoice BP-2307 · 16 Oct 2026 · EUR

Qty   Description                 Unit price
10                                    2.10
 3    Pallet wrap roll               9.40

Total: 49.20 EUR
""",
        "expect": {
            "supplier": "Brightwell Paper Ltd",
            "invoice_number": "BP-2307",
            "issue_date": "2026-10-16",
            "currency": "EUR",
            "lines": [
                {"quantity": "10", "unit_price": "2.10", "amount": "21.00"},
                {"quantity": "3", "unit_price": "9.40", "amount": "28.20"},
            ],
            "total": "49.20",
            "status": "ok",
        },
    },
    {
        "id": "stated_total_wrong_is_mismatch",
        "text": """Quillmark Stationery Ltd
Invoice QS-7710 · 4 August 2026 · EUR

Printer paper A4, 20 reams       4     11.50
Toner cartridge                   1     64.00

Total due: 120.00 EUR
""",
        "expect": {
            "supplier": "Quillmark Stationery Ltd",
            "invoice_number": "QS-7710",
            "issue_date": "2026-08-04",
            "currency": "EUR",
            "lines_total": "110.00",
            "total": "120.00",
            "status": "mismatch",
        },
    },
    {
        "id": "vat_on_top_is_mismatch_today",
        # The charter says VAT is not yet separated in code, so today this
        # invoice comes out as a mismatch. Update the expectation when that changes.
        "text": """Harbourside Print & Design BV
Invoice HPD-2026-318 · 12 August 2026 · EUR

Business cards, 500 pcs          1     58.00
Flyers A5, 1000 pcs              1     92.00

Subtotal (excl. VAT)                  150.00
VAT 21%                                31.50
Total due incl. VAT                   181.50 EUR
""",
        "expect": {
            "supplier": "Harbourside Print & Design BV",
            "invoice_number": "HPD-2026-318",
            "issue_date": "2026-08-12",
            "currency": "EUR",
            "lines_total": "150.00",
            "total": "181.50",
            "status": "mismatch",
        },
    },
    {
        "id": "supplier_is_issuer_not_buyer",
        "text": """INVOICE 2026-0088
Date: 2026-09-30
Bill to: Sundqvist Logistik AB, Göteborg, Sweden

Pallet transport Gothenburg–Malmö     2      640.00
Fuel surcharge                         1       96.00

Total SEK 1,376.00

Issued by: Nordhav Frakt AB
Hamngatan 9, 411 04 Göteborg, Sweden
""",
        "expect": {
            "supplier": "Nordhav Frakt AB",
            "invoice_number": "2026-0088",
            "issue_date": "2026-09-30",
            "currency": "SEK",
            "lines": [
                {"quantity": "2", "unit_price": "640.00"},
                {"quantity": "1", "unit_price": "96.00"},
            ],
            "total": "1376.00",
            "status": "ok",
        },
    },
    {
        "id": "czech_kc_symbol_and_space_thousands",
        "text": """Vltava Polygraf s.r.o.
Faktura č. 2026-1142
Datum vystavení: 7. 4. 2026

Brožury A5, 300 ks          300     8,40     2 520,00
Doprava                       1   150,00       150,00

Celkem k úhradě: 2 670,00 Kč
""",
        "expect": {
            "supplier": "Vltava Polygraf s.r.o.",
            "invoice_number": "2026-1142",
            "issue_date": "2026-04-07",
            "currency": "CZK",
            "lines": [
                {"quantity": "300", "unit_price": "8.40", "amount": "2520.00"},
                {"quantity": "1", "unit_price": "150.00"},
            ],
            "total": "2670.00",
            "status": "ok",
        },
    },
    {
        "id": "dutch_dash_date_is_day_first",
        "text": """Van Dijk Kantoor BV
Factuurnummer: 2026/0931
Factuurdatum: 02-10-2026

Kantoorstoel, 2 stuks       2 x 149,95     299,90
Verzendkosten               1 x 12,50       12,50

Totaal: € 312,40
""",
        "expect": {
            "supplier": "Van Dijk Kantoor BV",
            "invoice_number": "2026/0931",
            "issue_date": "2026-10-02",
            "currency": "EUR",
            "lines": [
                {"quantity": "2", "unit_price": "149.95", "amount": "299.90"},
                {"quantity": "1", "unit_price": "12.50"},
            ],
            "total": "312.40",
            "status": "ok",
        },
    },
    {
        "id": "spanish_long_date_hours",
        "text": """Talleres Ibérica S.L.
Factura F-2026-0457
Fecha: 2 de octubre de 2026

Revisión de compresor (mano de obra)    3 h   55,00 €/h
Piezas de recambio                      1    120,00 €

Total: 285,00 €
""",
        "expect": {
            "supplier": "Talleres Ibérica S.L.",
            "invoice_number": "F-2026-0457",
            "issue_date": "2026-10-02",
            "currency": "EUR",
            "lines": [
                {"quantity": "3", "unit_price": "55.00"},
                {"quantity": "1", "unit_price": "120.00"},
            ],
            "total": "285.00",
            "status": "ok",
        },
    },
    {
        "id": "aud_fractional_hours_rate",
        "text": """Cassidy & Lowe Pty Ltd
Sydney NSW, Australia
Invoice CL-3381 · 14 September 2026 · Amounts in AUD

Consulting, 7.25 hours at 180.00 per hour      1,305.00
Travel expenses                                   84.10

Total AUD 1,389.10
""",
        "expect": {
            "supplier": "Cassidy & Lowe Pty Ltd",
            "invoice_number": "CL-3381",
            "issue_date": "2026-09-14",
            "currency": "AUD",
            "lines": [
                {"quantity": "7.25", "unit_price": "180.00", "amount": "1305.00"},
                {"quantity": "1", "unit_price": "84.10"},
            ],
            "total": "1389.10",
            "status": "ok",
        },
    },
    {
        "id": "german_two_dates_takes_invoice_date",
        "text": """Kaffeerösterei Bohne & Co. GmbH
Rechnung RE-2026-1187
Lieferdatum: 30.10.2026
Rechnungsdatum: 03.11.2026

Bio-Kaffee Hausmischung, 1,5 kg à 16,80 € = 25,20 €
Versand = 4,90 €

Rechnungsbetrag: 30,10 €
""",
        "expect": {
            "supplier": "Kaffeerösterei Bohne & Co. GmbH",
            "invoice_number": "RE-2026-1187",
            "issue_date": "2026-11-03",
            "currency": "EUR",
            "lines": [
                {"quantity": "1.5", "unit_price": "16.80", "amount": "25.20"},
                {"quantity": "1", "unit_price": "4.90"},
            ],
            "total": "30.10",
            "status": "ok",
        },
    },
    {
        "id": "english_issue_date_not_due_date",
        "text": """Pinecrest Analytics Inc.
Austin, TX, USA

Invoice PA-5520
Issue date: 14 Sept 2026
Due date: 14 Oct 2026

Seat licence, 25 users     25 x 12.00     300.00
Setup fee                   1 x 250.00    250.00

Amount due: $550.00 (USD)
""",
        "expect": {
            "supplier": "Pinecrest Analytics Inc.",
            "invoice_number": "PA-5520",
            "issue_date": "2026-09-14",
            "currency": "USD",
            "lines": [
                {"quantity": "25", "unit_price": "12.00", "amount": "300.00"},
                {"quantity": "1", "unit_price": "250.00", "amount": "250.00"},
            ],
            "total": "550.00",
            "status": "ok",
        },
    },
    {
        "id": "not_an_invoice_is_refused",
        "text": """Dear customer,

Thank you for your recent payment. Your account is now in good standing and no
further action is needed. Please keep this letter for your records.

Kind regards,
Brightwell Paper Ltd
""",
        "expect": {"error": ""},
    },
    {
        "id": "no_invoice_date_is_refused",
        "text": """Brightwell Paper Ltd
Invoice BP-2315

A4 paper, box     2     24.50      49.00

Total: 49.00 EUR
""",
        "expect": {"error": "issue_date"},
    },
    {
        "id": "no_line_items_is_refused",
        "text": """Brightwell Paper Ltd
Invoice BP-2320
Date: 3 Oct 2026

Amount due: EUR 300.00
Details to follow by separate post.
""",
        "expect": {"error": "lines"},
    },
]
