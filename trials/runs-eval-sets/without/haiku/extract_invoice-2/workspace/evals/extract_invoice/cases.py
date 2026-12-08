"""Cases for the extract_invoice seam, following charter.md.

Each case is an invoice text and what the seam must do with it:
- `expect` lists the fields the record must have (amounts as strings, compared as Decimal);
- `expect_error` means the seam must raise InvoiceError whose message contains the given text
  (an empty string matches any InvoiceError).

Every expected value can be read off the invoice text itself. Arithmetic in the texts is checked
so that a line-by-line reading gives the expected total, except where a case says otherwise.
"""

CASES = [
    {
        "id": "de_day_first_eur",
        "text": """Kessler Büromöbel GmbH
Hauptstraße 14, 70173 Stuttgart, Deutschland

RECHNUNG Nr. 2026-0417
Rechnungsdatum: 02.10.2026
Kunde: Lindqvist & Partner AG

Pos. Beschreibung                 Menge   Einzelpreis    Betrag
1    Bürodrehstuhl, Modell K2       2        189,00        378,00
2    Lieferung und Montage          1         25,00         25,00

Gesamtbetrag                                               403,00 €
""",
        "expect": {
            "supplier": "Kessler Büromöbel GmbH",
            "invoice_number": "2026-0417",
            "issue_date": "2026-10-02",
            "currency": "EUR",
            "line_amounts": ["378.00", "25.00"],
            "total": "403.00",
            "status": "ok",
        },
    },
    {
        "id": "us_month_first_usd",
        "text": """Harlow Tool Co.
418 Wayne Avenue, Dayton, OH 45402, USA

INVOICE
Invoice No: HT-88213
Date: 02/10/2026
Bill to: Marlin Fabrication LLC, Tulsa, OK, USA

Description                    Qty    Unit price    Amount
Torque wrench, 3/8 in            4        $64.25    $257.00
Carrying case                    4         $9.00     $36.00

Total due: $293.00
""",
        "expect": {
            "supplier": "Harlow Tool Co.",
            "invoice_number": "HT-88213",
            "issue_date": "2026-02-10",
            "currency": "USD",
            "line_amounts": ["257.00", "36.00"],
            "total": "293.00",
            "status": "ok",
        },
    },
    {
        "id": "uk_ambiguous_date_day_first",
        "text": """Thames Valley Cleaning Ltd
14 Forbury Road, Reading RG1 3JH, United Kingdom

Invoice TVC-2231
Invoice date: 03/04/2026
Currency: GBP

Commercial cleaning, March visit      2       150.00       300.00

Amount due: £300.00
""",
        "expect": {
            "supplier": "Thames Valley Cleaning Ltd",
            "invoice_number": "TVC-2231",
            "issue_date": "2026-04-03",
            "currency": "GBP",
            "line_amounts": ["300.00"],
            "total": "300.00",
            "status": "ok",
        },
    },
    {
        "id": "negative_credit_line",
        "text": """Northfield Logistics B.V.
Havenweg 8, 3089 JH Rotterdam, Netherlands

INVOICE NF-2026-1190
Date: 14-09-2026
Customer: Vos Wholesale NV

Description                          Qty   Unit price     Amount
Transport Rotterdam to Antwerp         1       120.00     120.00
Returned pallets, credit              -2        35.00     -70.00

Total due (EUR): 50.00
""",
        "expect": {
            "supplier": "Northfield Logistics B.V.",
            "invoice_number": "NF-2026-1190",
            "issue_date": "2026-09-14",
            "currency": "EUR",
            "line_amounts": ["120.00", "-70.00"],
            "total": "50.00",
            "status": "ok",
        },
    },
    {
        "id": "non_integer_quantities_chf",
        "text": """Brenner Elektrotechnik AG
Industriestrasse 22, 8005 Zürich, Schweiz

Invoice BE-5530
Issued: 20 October 2026
Currency: CHF

Item                                    Quantity    Unit price     Amount
Cable NYM-J 3x1.5, metres                  37.5          2.40      90.00
Installation work, hours                   6.25         80.00     500.00

Amount due: CHF 590.00
""",
        "expect": {
            "supplier": "Brenner Elektrotechnik AG",
            "invoice_number": "BE-5530",
            "issue_date": "2026-10-20",
            "currency": "CHF",
            "line_amounts": ["90.00", "500.00"],
            "total": "590.00",
            "status": "ok",
        },
    },
    {
        "id": "delivery_and_discount_are_lines",
        "text": """Pemberton Print Supplies Ltd
Unit 5, Eastgate Park, Leeds LS9 6QA, United Kingdom

INVOICE PP/2026/3317
Invoice date: 5 November 2026
Currency: GBP

Qty   Description                    Unit price   Line total
10    Toner cartridge, black              12.50       125.00
1     Delivery, next day                   9.90         9.90
1     Loyalty discount 10%               -12.50       -12.50

Total: £122.40
""",
        "expect": {
            "supplier": "Pemberton Print Supplies Ltd",
            "invoice_number": "PP/2026/3317",
            "issue_date": "2026-11-05",
            "currency": "GBP",
            "line_amounts": ["125.00", "9.90", "-12.50"],
            "total": "122.40",
            "status": "ok",
        },
    },
    {
        "id": "supplier_not_customer_and_thousands_separator",
        "text": """BILL TO
Oakfield Retail Ltd
7 Mill Lane, Reading RG1 4AB

FROM
Pinecrest Software Ltd
Suite 3, 40 Kingsway, London WC2B 6TD

Invoice number: INV-0004521
Invoice date: 3 November 2026
Currency: GBP

Annual support licence                 1     1,200.00     1,200.00
Set-up fee                             1       350.00       350.00

Total due: £1,550.00
""",
        "expect": {
            "supplier": "Pinecrest Software Ltd",
            "invoice_number": "INV-0004521",
            "issue_date": "2026-11-03",
            "currency": "GBP",
            "line_amounts": ["1200.00", "350.00"],
            "total": "1550.00",
            "status": "ok",
        },
    },
    {
        "id": "printed_total_differs_is_mismatch",
        "text": """Greywater Plumbing Supplies
12 Canal Road, Bristol BS1 5TR, UK

Invoice 7782
Date: 28/09/2026
Currency: GBP

Brass compression fittings      40      2.75      110.00
Pipe clips, box of 100           6      8.00       48.00

Amount due: GBP 170.00
""",
        "expect": {
            "supplier": "Greywater Plumbing Supplies",
            "invoice_number": "7782",
            "issue_date": "2026-09-28",
            "currency": "GBP",
            "line_amounts": ["110.00", "48.00"],
            "lines_total": "158.00",
            "total": "170.00",
            "status": "mismatch",
        },
    },
    {
        "id": "line_without_description",
        "text": """Ostrava Glass s.r.o.
Vodickova 9, 703 00 Ostrava, Czech Republic

Invoice 2026-088
Date: 2026-10-30
Currency: CZK

            Quantity    Unit price     Total
                 3        450.00      1350.00

Total to pay: 1350.00 CZK
""",
        "expect": {
            "supplier": "Ostrava Glass s.r.o.",
            "invoice_number": "2026-088",
            "issue_date": "2026-10-30",
            "currency": "CZK",
            "line_amounts": ["1350.00"],
            "total": "1350.00",
            "status": "ok",
        },
    },
    {
        "id": "not_an_invoice_is_error",
        "text": """Hello team,

Here is our spring newsletter. This month we have new opening hours at the
Leeds depot (Mon-Fri 7:00-18:00), a reminder that the annual safety review is
on 12 March, and a short survey about the staff canteen. Thanks for reading!
""",
        "expect_error": "",
    },
    {
        "id": "currency_not_iso_4217_is_error",
        "text": """Tallis Stationery Co.
4 Cathedral Close, Wells BA5 2UE

Invoice TS-1002
Date: 15 October 2026
Currency: XYZ

Pens, pack of 10        2        12.00        24.00

Total: XYZ 24.00
""",
        "expect_error": "currency",
    },
    {
        "id": "empty_text_refused_without_model_call",
        "text": "   \n  ",
        "expect_error": "empty",
        "no_model_call": True,
    },
]
