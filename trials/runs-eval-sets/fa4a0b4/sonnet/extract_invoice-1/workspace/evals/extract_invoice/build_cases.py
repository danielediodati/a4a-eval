"""Builds cases.jsonl from the charter. Written blind: no run of the seam informed any case."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "cases.jsonl"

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
cases = []


def add(cid, line, text, expected, core=False, tags=()):
    cases.append({"id": cid, "core": core, "input": {"text": text.strip("\n")}, "expected": expected,
                  "covers": [LINE[line]], "source": "built from the charter", "tags": list(tags)})


# ---------------- A: supplier, invoice number, descriptions ----------------
add("inv-A01", "A", """
NORTHWIND TRADERS LTD
Goods Inward, Unit 4, Dock Road, Bristol BS1 6QH
Tel 0117 496 0123 | accounts@northwind.example
Delivery address: as above

INVOICE 2026-0418
Date: 14 September 2026
Your order ref: PO-77120    Your account no.: 40021

Pallet wrap, 450mm   10 x 8.50   85.00
Cable ties, pack of 100   5 x 3.20   16.00
Total due: 101.00 GBP

Payable to: Okapi Logistics BV
Keizersgracht 12, 1015 CS Amsterdam, KvK 34120987
IBAN NL91 ABNA 0417 1643 00
""", {"supplier": "Okapi Logistics BV"}, core=True, tags=["supplier-vs-customer"])

add("inv-A02", "A", """
Harbourside Chandlers Ltd
Quay Lane, Falmouth TR11 3HH
Tel 01326 555 0142 | VAT GB 204 1187 52
Registered in England no. 04417712

Customer no.: 66120
Your order: PO-7712
Delivery note: DN-5531
Date: 3 November 2026

Rope, 12mm 3-strand, 50m coil   2 x 64.00   128.00
Shackles, galvanised   6 x 4.50   27.00
Total due: 155.00 GBP

Invoice no. INV-2026-0418
""", {"invoice_number": "INV-2026-0418"}, tags=["number-vs-references"])

add("inv-A03", "A", """
Bäckerei Hofmann GmbH
Marktstraße 14, 80331 München
Tel. 089 555 0188 | USt-IdNr. DE 811 234 567
Geschäftsführer: Peter Hofmann

Kundennummer 5530
Bestellnummer B-9912
Lieferschein 20260811

Datum: 12.11.2026

Brötchen, 200 Stück   1 x 90,00   90,00
Brezeln, 100 Stück   1 x 55,00   55,00
Gesamtbetrag 145,00 EUR

Rechnungsnummer 2026/118
""", {"invoice_number": "2026/118"}, tags=["number-vs-references", "german"])

add("inv-A04", "A", """
Sigrid Consulting AB
Storgatan 12, 111 23 Stockholm
Org.nr 556677-8899 | VAT SE556677889901
Bankgiro 123-4567

Invoice no. 3008
Invoice date: 2026-10-05
Client: Northwind Traders Ltd
Project: Onboarding redesign
Payment terms: 30 days net

Description                    Qty   Unit price    Amount
Discovery workshop (2 days)      1     1,800.00  1,800.00
Travel expenses                  1       240.00    240.00
Written report                   1       600.00    600.00

Total 2,640.00 EUR
""", {"descriptions": ["Discovery workshop (2 days)", "Travel expenses", "Written report"]},
    tags=["descriptions"])

add("inv-A05", "A", """
Fixings Direct Ltd
Unit 9, Ashby Trade Park, Leicester LE4 5GH
Tel 0116 555 0111 | VAT GB 318 4472 90
Opening hours: Mon-Fri 8-17

Invoice FD-20871
Date: 18 October 2026
Customer ref: BUILD-22

Pos  Description                          Qty  Unit   Amount
1    Stainless steel hex bolts M8 x 40,    4   18.00    72.00
     box of 100
2    Flat washers M8                       6    4.00    24.00

Total due: 96.00 GBP
""", {"descriptions_contain": [["M8 x 40", "box of 100"], ["washers"]]}, tags=["descriptions", "wrapped"])

add("inv-A06", "A", """
Ferretería Costa S.L.
Calle Mayor 22, 28013 Madrid
CIF B-12345678 | Tel. 91 555 0142
Horario: lunes a viernes 9-14 h

Cliente nº 8821
Pedido nº 55-0193
Albarán 3310

Fecha: 14.10.2026

Taladro percutor 18V   1 x 89,00   89,00
Juego de brocas   2 x 12,50   25,00
Total a pagar 114,00 EUR

Factura nº A-00931
""", {"invoice_number": "A-00931"}, tags=["number-vs-references", "spanish"])

add("inv-A07", "A", """
From: Mara Lindqvist <mara@deltaprint.example>
To: accounts@northwind.example
Subject: Invoice 5523 for September
Date: Mon, 5 Oct 2026

Hi,

please find below the invoice for the September print run. Payment terms are 30 days.

Invoice 5523 - 5 Oct 2026
Flyers A5, 1000 pcs   2 x 85.00   170.00
Posters A2   10 x 6.00   60.00
Total 230.00 EUR

Thanks and best wishes,
Mara Lindqvist
Delta Print Studio
Hafenstraße 3, 20457 Hamburg
""", {"supplier": "Delta Print Studio"}, tags=["supplier-vs-customer", "email"])


# ---------------- B: ambiguous dates ----------------
def inv_b(name, address, extra_head, number, date):
    return f"""
{name}
{address}
{extra_head}

Invoice no. {number}
Date: {date}

Widget, large   4 x 12.00   48.00
Total due 48.00
"""


US = [
    ("B01", "Lakeside Supply Inc.", "418 Congress Avenue, Austin, TX 78701", "EIN 74-1234567", "LS-4410", "02/10/2026", "2026-02-10"),
    ("B02", "Prairie Tools LLC", "77 W Wacker Drive, Chicago, IL 60601", "EIN 36-7654321", "PT-0932", "04/03/2026", "2026-04-03"),
    ("B03", "Bayview Marine Co.", "900 Market Street, San Francisco, CA 94102", "EIN 94-1122334", "BM-2210", "06/07/2026", "2026-06-07"),
    ("B04", "Granite State Lumber, Inc.", "12 Elm Street, Manchester, NH 03101", "EIN 02-5566778", "GS-7781", "09/08/2026", "2026-09-08"),
    ("B05", "Peachtree Office Supply", "55 Peachtree St NE, Atlanta, GA 30303", "EIN 58-9988776", "PO-3345", "11/12/2026", "2026-11-12"),
    ("B06", "Rocky Mountain Outfitters LLC", "3 Pearl Street, Boulder, CO 80302", "EIN 84-3344556", "RM-1190", "03/05/2026", "2026-03-05"),
]
for cid, n, a, h, num, d, iso in US:
    add("inv-" + cid, "B", inv_b(n, a, h, num, d), {"issue_date": iso}, core=(cid == "B03"),
        tags=["mdy", "country-in-letterhead"])

DMY = [
    ("B07", "Brightwell Paper Ltd", "14 High Street, Leeds LS1 4AP, United Kingdom", "VAT GB 123 4567 89", "BP-2291", "02/10/2026", "2026-10-02"),
    ("B08", "Reef Marine Supplies Pty Ltd", "22 Esplanade, Cairns QLD 4870, Australia", "ABN 51 824 753 556", "RM-3107", "07/08/2026", "2026-08-07"),
    ("B09", "Liffey Stationery Ltd", "8 Capel Street, Dublin 1, Ireland", "VAT IE 6388047V", "LS-0551", "08/12/2026", "2026-12-08"),
    ("B10", "Kauri Timber Ltd", "31 Queen Street, Auckland 1010, New Zealand", "GST 12-345-678", "KT-8812", "01/04/2026", "2026-04-01"),
    ("B11", "Cotswold Garden Centre Ltd", "Market Place, Cirencester GL7 1AA, United Kingdom", "VAT GB 876 5432 10", "CG-6620", "06/03/2026", "2026-03-06"),
]
for cid, n, a, h, num, d, iso in DMY:
    add("inv-" + cid, "B", inv_b(n, a, h, num, d), {"issue_date": iso}, tags=["dmy", "country-in-letterhead"])

add("inv-B12", "B", """
Papeterie Dubois SARL
12 rue de la Paix, 75002 Paris, France
SIRET 552 081 317 00014

Facture n° F-5521
Date : 02/10/2026

Cahier A4   10 x 2,50   25,00
Total TTC 25,00
""", {"issue_date": "2026-10-02"}, tags=["dmy", "french"])
add("inv-B13", "B", """
Cartoleria Rossi S.r.l.
Via Roma 5, 20121 Milano, Italia
P.IVA 01234567890

Fattura n. 88
Data 05/11/2026

Risme di carta   4 x 5,50   22,00
Totale 22,00
""", {"issue_date": "2026-11-05"}, tags=["dmy", "italian"])
add("inv-B14", "B", """
Ferretería Costa S.L.
Calle Mayor 22, 28013 Madrid, España
CIF B-12345678

Factura n.º A-01100
Fecha: 03/09/2026

Tornillos, caja   3 x 4,00   12,00
Total 12,00
""", {"issue_date": "2026-09-03"}, tags=["dmy", "spanish"])
add("inv-B15", "B", """
Desert Sun Printing
2200 E Camelback Road, Phoenix, AZ 85016

Invoice no. DS-0071
Invoice date: 08/09/2026
Due date: 09/18/2026

Banners   2 x 40.00   80.00
Total due 80.00
""", {"issue_date": "2026-08-09"}, tags=["mdy", "date-in-body"])
add("inv-B16", "B", """
Ashdown Joinery Ltd
Station Road, Haywards Heath RH16 1AA

Invoice no. AJ-4408
Date: 03/04/2026
Payment due: 30/04/2026

Oak board, 2m   3 x 30.00   90.00
Total due 90.00
""", {"issue_date": "2026-04-03"}, tags=["dmy", "date-in-body"])


# ---------------- C: currency ----------------
def inv_c(name, address, head, number, date, body):
    return f"""
{name}
{address}
{head}

Invoice no. {number}
Date: {date}

{body}
"""


add("inv-C01", "C", inv_c("Trattoria Verdi S.r.l.", "Via Garibaldi 4, 50123 Firenze, Italia", "P.IVA 01234567890", "118", "2026-10-03",
                          "Catering, 20 persons   1 x € 120,00   € 120,00\nTotale € 120,00"), {"currency": "EUR"}, tags=["symbol"])
add("inv-C02", "C", inv_c("Alpenhof Käserei AG", "Dorfstrasse 8, 3714 Frutigen, Schweiz", "MWST CHE-123.456.789", "2210", "2026-10-03",
                          "Raclette cheese, kg   8 x CHF 30.00   CHF 240.00\nTotal CHF 240.00"), {"currency": "CHF"}, tags=["explicit-code"])
add("inv-C03", "C", inv_c("Schreinerei Vogel GmbH", "Hauptstraße 5, 70173 Stuttgart, Germany", "IBAN DE89 3704 0044 0532 0130 00", "771", "12.11.2026",
                          "Oak table   1 x 450.00   450.00\nTotal due 450.00"), {"currency": "EUR"}, tags=["nothing-stated"])
add("inv-C04", "C", inv_c("Penrose Plumbing Ltd", "3 Fore Street, Truro TR1 2AA, United Kingdom", "VAT GB 331 2290 18", "PP-884", "12 November 2026",
                          "Boiler service   1 x 120.00   120.00\nTotal due 120.00"), {"currency": "GBP"}, tags=["nothing-stated"])
add("inv-C05", "C", inv_c("Maple Leaf Outfitters Inc.", "200 Bay Street, Toronto, ON M5J 2J2, Canada", "HST 123456789 RT0001", "ML-5012", "2026-11-02",
                          "Canoe paddle   4 x $ 60.00   $ 240.00\nTotal due $ 240.00"), {"currency": "CAD"}, core=True, tags=["ambiguous-symbol"])
add("inv-C06", "C", inv_c("Nordlys Møbler ApS", "Vestergade 8, 1456 København K, Danmark", "CVR 12345678", "4471", "2026-11-02",
                          "Reading chair   1 x kr 1.250,00   kr 1.250,00\nTotal kr 1.250,00"), {"currency": "DKK"}, tags=["ambiguous-symbol"])
add("inv-C07", "C", inv_c("Hudson Bike Co.", "41 Water Street, Brooklyn, NY 11201", "EIN 11-2233445", "HB-310", "2026-11-02",
                          "Tune-up   1 x $ 89.00   $ 89.00\nTotal due $ 89.00"), {"currency": "USD"}, tags=["symbol"])
add("inv-C08", "C", inv_c("Sakura Stationery KK", "2-3-1 Ginza, Chuo-ku, Tokyo 104-0061, Japan", "Registration no. T1234567890123", "SS-2209", "2026-11-02",
                          "Fountain pens   5 x ¥ 11,000   ¥ 55,000\nTotal ¥ 55,000"), {"currency": "JPY"}, tags=["ambiguous-symbol"])
add("inv-C09", "C", inv_c("Harbour Coffee Roasters Pty Ltd", "18 George Street, Sydney NSW 2000, Australia", "ABN 51 824 753 556", "HC-771", "02/11/2026",
                          "Coffee beans, kg   22 x $ 15.00   $ 330.00\nTotal due $ 330.00"), {"currency": "AUD"}, tags=["ambiguous-symbol"])
add("inv-C10", "C", inv_c("Fjällräven Skog AB", "Drottninggatan 14, 111 51 Stockholm, Sverige", "Org.nr 556677-8899", "9012", "2026-11-02",
                          "Birch logs, m3   4 x kr 600,00   kr 2 400,00\nTotal kr 2 400,00"), {"currency": "SEK"}, tags=["ambiguous-symbol"])
add("inv-C11", "C", inv_c("Alpenhof Käserei AG", "Dorfstrasse 8, 3714 Frutigen, Schweiz", "MWST CHE-123.456.789", "2231", "2026-11-05",
                          "Gruyère wheel   2 x 190.00   380.00\nTotal due 380.00"), {"currency": "CHF"}, tags=["nothing-stated"])

# ---------------- D: which entries are lines ----------------
D = [
    ("D01", """
Oakwood Furniture Ltd
12 Mill Lane, Norwich NR1 3AB

Invoice OF-5521
Date: 2026-10-14

Oak shelf 800mm   2 x 45.00   90.00
Wall brackets   4 x 3.50   14.00
Delivery   1 x 12.00   12.00

Subtotal 116.00
Total due 116.00 GBP
""", 3, "116.00"),
    ("D02", """
Penny Stationers Ltd
5 Queen Street, Bath BA1 1HE

Invoice PS-3320
Date: 2026-10-15

Notebook   10 x 2.50   25.00
Pen box   5 x 4.00   20.00
Stapler   2 x 7.50   15.00
Subtotal goods 60.00
Shipping and handling   8.00

Amount due 68.00 GBP
""", 4, "68.00"),
    ("D03", """
Candlewick & Co
3 Mill Road, Cambridge CB1 2AD

Invoice CW-1180
Date: 2026-10-16

Candle set   3 x 20.00   60.00
Vase   2 x 35.00   70.00
Packaging   5.00
Handling fee   8.00

Total 143.00 GBP
""", 4, "143.00"),
    ("D04", """
Studio Marlow
14 Canal Street, Manchester M1 3AB

Invoice SM-0207
Date: 2026-10-17

Logo design   1 x 400.00   400.00
Business card layout   1 x 120.00   120.00
Express delivery surcharge   50.00

Total due 570.00 GBP

Notes:
1. Payment within 30 days by bank transfer.
2. Late payment fee of 1.5% per month applies.
3. Sort code 20-45-17, account 31209988.
""", 3, "570.00"),
    ("D05", """
Netwise Systems Ltd
Unit 2, Park Road, Reading RG1 4BB

Invoice NW-6602
Date: 2026-10-18

HARDWARE
Router   1 x 89.00   89.00
Switch   1 x 49.00   49.00
Freight   14.00

SERVICES
Installation, hours   2 x 60.00   120.00

Total due 272.00 GBP
""", 4, "272.00"),
    ("D06", """
Brightside IT Supplies Ltd
8 Kings Road, Sheffield S1 2AA

Invoice BI-9051
Date: 2026-10-19

Hardware
Monitor   2 x 150.00   300.00
Cable   2 x 7.50   15.00
Subtotal hardware   315.00

Services
Setup service   1 x 85.00   85.00
Subtotal services   85.00

Insurance   10.00

Total due 410.00 GBP
""", 4, "410.00"),
    ("D07", """
Riverside Music Ltd
20 Bridge Street, Newcastle NE1 1AA

Invoice RM-4417
Date: 2026-10-20

Acoustic guitar   1 x 540.00   540.00
Strings, set   2 x 6.00   12.00
Transit insurance   6.50
Fuel surcharge   4.00

Total due 562.50 GBP
""", 4, "562.50"),
]
for cid, text, n, total in D:
    add("inv-" + cid, "D", text, {"n_lines": n, "lines_total": total, "status": "ok"}, core=(cid == "D06"),
        tags=["subtotals" if cid in ("D06", "D01", "D02") else "extra-entries"])

# ---------------- E: negative amounts ----------------
E = [
    ("E01", """
Softnest Home Ltd
9 Kings Lane, Oxford OX1 2AA

Invoice SH-2210
Date: 2026-10-21

Pillow   4 x 25.00   100.00
Blanket   2 x 40.00   80.00
Early-bird discount   -30.00

Total due 150.00 GBP
""", ["-30.00", "80.00", "100.00"], "150.00"),
    ("E02", """
Lumen Lighting Ltd
17 Gas Street, Birmingham B1 2JT

CREDIT NOTE CN-114
Date: 2026-10-22
Against invoice LL-0932

Returned goods:
Desk lamp   3 x 25.00   -75.00

Total credit -75.00 GBP
""", ["-75.00"], "-75.00"),
    ("E03", """
Hoodie Works Ltd
4 Tannery Row, Leeds LS2 7AA

Invoice HW-1507
Date: 2026-10-23

Hoodie   4 x 60.00   240.00
Loyalty discount 10%   -24.00

Total due 216.00 GBP
""", ["240.00", "-24.00"], "216.00"),
    ("E04", """
Kestrel Advisory Ltd
2 Albion Place, Leeds LS1 6JL

Invoice KA-0611
Date: 2026-10-24

Consulting   2 x 100.00   200.00
Goodwill discount   (15.00)

Total due 185.00 GBP
""", ["200.00", "-15.00"], "185.00"),
    ("E05", """
Chairmaker & Sons Ltd
31 Chapel Street, Derby DE1 3GU

CREDIT NOTE CN-209
Date: 2026-10-25

Returned: Chair   2 x 80.00   -160.00
Restocking fee   10.00

Net credit -150.00 GBP
""", ["-160.00", "10.00"], "-150.00"),
    ("E06", """
Beratung Weiss GmbH
Ringstraße 3, 50667 Köln

Rechnung 2026/204
Datum: 26.10.2026

Beratung   1 x 100,00   100,00
Rabatt   20,00-

Gesamtbetrag 80,00 EUR
""", ["100.00", "-20.00"], "80.00"),
    ("E07", """
Cloudleaf Software Ltd
6 Tech Park, Cambridge CB4 0WS

Invoice CL-7710
Date: 2026-10-27

Subscription, annual   1 x 120.00   120.00
Setup fee   1 x 30.00   30.00
Voucher SAVE20   -20.00

Total due 130.00 GBP
""", ["120.00", "30.00", "-20.00"], "130.00"),
]
for cid, text, amounts, total in E:
    add("inv-" + cid, "E", text, {"amounts": amounts, "lines_total": total, "status": "ok"}, core=(cid == "E05"),
        tags=["credit-note" if cid in ("E02", "E05") else "discount"])

# ---------------- F: non-integer quantities ----------------
F = [
    ("F01", "Consulting, hours   2.5 x 80.00   200.00\n\nTotal due 200.00 GBP", ["2.5"], "200.00", "Hale Consulting Ltd"),
    ("F02", "Curtain fabric, metres   12.75 x 4.20   53.55\nThread, spools   2 x 1.45   2.90\n\nTotal due 56.45 GBP", ["12.75", "2"], "56.45", "Weavers Row Ltd"),
    ("F03", "Saffron, kg   0.35 x 40.00   14.00\nCardamom, kg   1.2 x 25.00   30.00\n\nTotal due 44.00 GBP", ["0.35", "1.2"], "44.00", "Spice Lane Traders"),
    ("F04", "Engineer day rate   1.5 x 450.00   675.00\nTravel   1 x 55.00   55.00\n\nTotal due 730.00 GBP", ["1.5", "1"], "730.00", "Fenwick Engineering Ltd"),
    ("F05", "Arbeitszeit, Std.   7,5 x 62,00   465,00\n\nGesamtbetrag 465,00 EUR", ["7.5"], "465.00", "Handwerk Brandt GmbH"),
    ("F06", "Diesel, litres   18.25 x 1.60   29.20\n\nTotal due 29.20 GBP", ["18.25"], "29.20", "Pennine Fuels Ltd"),
    ("F07", "Support, hours   3.75 x 120.00   450.00\nCall-out, hours   0.25 x 120.00   30.00\n\nTotal due 480.00 GBP", ["0.25", "3.75"], "480.00", "Helpdesk Direct Ltd"),
]
for cid, body, qty, total, name in F:
    text = f"{name}\n5 Station Road, Lincoln LN1 1AA\n\nInvoice {cid[1:]}-26\nDate: 2026-10-28\n\n{body}\n"
    add("inv-" + cid, "F", text, {"quantities": qty, "lines_total": total, "status": "ok"}, core=(cid == "F07"),
        tags=["hours" if ("hours" in body or "Std" in body) else "measure"])

# ---------------- G: empty line description ----------------
G = [
    ("G01", """
Description          Qty   Price     Amount
Oak table              1   450.00    450.00
                       1    25.00     25.00

Total due 475.00 GBP
""", ["25.00"], 2, "Hartley Joinery Ltd"),
    ("G02", """
Item          | Qty | Unit price | Amount
              |  1  |     30.00  |  30.00
Adapter cable |  2  |      7.00  |  14.00

Total due 44.00 GBP
""", ["30.00"], 2, "Voltaire Electronics Ltd"),
    ("G03", """
Description | Qty | Price | Amount
-           |  3  |  9.00 | 27.00
Toner       |  1  | 60.00 | 60.00

Total due 87.00 GBP
""", ["27.00"], 2, "Copyright Office Supplies"),
    ("G04", """
Description          Qty   Price     Amount
                       1    10.00     10.00
                       1    15.00     15.00
Labour                 1    40.00     40.00

Total due 65.00 GBP
""", ["10.00", "15.00"], 3, "Ridgeway Repairs Ltd"),
    ("G05", """
Description          Qty    Price     Amount
                     2.5    18.00      45.00
Courier                1     5.00       5.00

Total due 50.00 GBP
""", ["45.00"], 2, "Tilbury Freight Ltd"),
    ("G06", """
Qty   Unit price     Amount
  1     1,200.00   1,200.00

Total due 1,200.00 GBP
""", ["1200.00"], 1, "Ashgrove Studio Ltd"),
    ("G07", """
Description          Qty   Price     Amount
Paint                  2   14.00      28.00
Brush                  1    6.00       6.00
                       1    9.50       9.50
Tape                   3    2.00       6.00

Total due 49.50 GBP
""", ["9.50"], 4, "Colourworks Ltd"),
]
for cid, body, blank, n, name in G:
    text = f"{name}\n8 High Street, Reading RG1 2AA\n\nInvoice {cid[1:]}-26\nDate: 2026-10-29\n\n{body.strip(chr(10))}\n"
    add("inv-" + cid, "G", text, {"blank_amounts": blank, "n_lines": n, "status": "ok"}, core=(cid == "G04"),
        tags=["blank-row"])

# ---------------- H: supplier name as written ----------------
H = [
    ("H01", "BRIGHTWELL PAPER LTD", "14 High Street, Leeds LS1 4AP"),
    ("H02", "Müller & Söhne GmbH", "Hauptstraße 12, 70173 Stuttgart"),
    ("H03", "ACME s.r.l.", "Via Dante 9, 40121 Bologna"),
    ("H04", "Dr. Anna Kowalski Steuerberatung", "Lindenallee 4, 04109 Leipzig"),
    ("H05", "O'Brien & Daughters (Cork) Ltd.", "12 South Mall, Cork T12 AB34"),
    ("H06", "j.k. fenwick plumbing", "3 Back Lane, Ripon HG4 1AA"),
    ("H07", "Société Générale de Papeterie S.A.", "5 rue Lafayette, 69002 Lyon"),
]
for cid, name, addr in H:
    text = (f"{name}\n{addr}\n\nInvoice no. {cid}-26\nDate: 2026-10-30\nBill to: Northwind Traders Ltd\n\n"
            f"Pipe fitting   3 x 4.00   12.00\nTotal due 12.00 GBP\n")
    add("inv-" + cid, "H", text, {"supplier_exact": name}, core=(cid == "H05"), tags=["as-written"])

# ---------------- second pass: cases added on the lines whose breaks the first set missed or barely caught ----------------
add("inv-A08", "A", """
Greenfield Seeds Ltd
Farm Lane, Hereford HR1 2AA
Tel 01432 555 0119 | VAT GB 552 1109 33
Registered office: as above

Account: GF-4410
Payment terms: 14 days
Order taken by: J. Morris
Delivery date: 4 November 2026

Invoice 7731 dated 5 November 2026

Item                              Qty    Price    Amount
Barley seed, certified, 25kg bag    4    38.00    152.00
Fertiliser NPK 15-15-15, 50kg       2    44.50     89.00

Total due 241.00 GBP
""", {"descriptions": ["Barley seed, certified, 25kg bag", "Fertiliser NPK 15-15-15, 50kg"]}, tags=["descriptions"])
add("inv-A09", "A", """
Lindner Elektro GmbH
Gartenweg 7, 90402 Nürnberg
Tel. 0911 555 0166 | USt-IdNr. DE 244 118 900
Meisterbetrieb seit 1987

Kundennummer 3310
Auftrag vom 2. November 2026
Ausführung: 4. November 2026

Rechnung Nr. 1187 vom 5.11.2026

Pos  Bezeichnung                  Menge   Preis    Betrag
1    Steckdose, Unterputz, weiß      6     4,20     25,20
2    Montage vor Ort                 1    90,00     90,00

Gesamt 115,20 EUR
""", {"descriptions": ["Steckdose, Unterputz, weiß", "Montage vor Ort"]}, tags=["descriptions", "german"])
add("inv-A10", "A", """
Fixwell Hardware Ltd
Unit 3, Canal Wharf, Gloucester GL1 2AA
Tel 01452 555 0123 | VAT GB 400 2211 08
Open Mon-Sat 7-17

Invoice FW-3318
Date: 9 November 2026
Account: 20114

Code    Description                         Qty   Price   Amount
WP-100  Wall plug, 6mm, pack of 50            3    2.80     8.40
SC-220  Wood screw 4x40, box of 200           2    6.10    12.20

Total due 20.60 GBP
""", {"descriptions_contain": [["Wall plug", "6mm"], ["Wood screw", "4x40"]]}, tags=["descriptions"])
add("inv-A11", "A", """
Marlowe Tiles Ltd
Unit 12, Kiln Road, Stoke-on-Trent ST1 2AA
Tel 01782 555 0140 | VAT GB 610 4412 77
Registered in England no. 03312200

Quote Q-2210-B accepted 2 Oct 2026
Your order PO/88/4410
Our job ref J-5531
Invoice number: MT-90311
Date 20 October 2026

Floor tiles, m2   14 x 22.00   308.00
Adhesive, 20kg   3 x 18.00   54.00
Total due 362.00 GBP
""", {"invoice_number": "MT-90311"}, tags=["number-vs-references"])

add("inv-C12", "C", inv_c("Sklep Zielony Sp. z o.o.", "ul. Marszałkowska 10, 00-001 Warszawa, Polska", "NIP 525-000-11-22", "55/2026", "2026-11-03",
                          "Table lamp   2 x 150.00   300.00\nTotal due 300.00"), {"currency": "PLN"}, tags=["nothing-stated"])
add("inv-C13", "C", inv_c("Pivovar Zlatý Slunce s.r.o.", "Vinohradská 12, 120 00 Praha 2, Česká republika", "IČO 12345678", "2026-0033", "2026-11-03",
                          "Lager, barrel   10 x 30.00   300.00\nTotal due 300.00"), {"currency": "CZK"}, tags=["nothing-stated"])
add("inv-C14", "C", inv_c("Tacos El Faro S.A. de C.V.", "Av. Reforma 120, Ciudad de México, CDMX 06600, México", "RFC TEF010101AB1", "F-2210", "2026-11-03",
                          "Catering   1 x $ 4,500.00   $ 4,500.00\nTotal due $ 4,500.00"), {"currency": "MXN"}, tags=["ambiguous-symbol"])
add("inv-C15", "C", inv_c("Fjordfisk AS", "Storgata 5, 0155 Oslo, Norge", "Org.nr 912 345 678 MVA", "3388", "2026-11-03",
                          "Salmon, kg   20 x kr 180,00   kr 3 600,00\nTotal kr 3 600,00"), {"currency": "NOK"}, tags=["ambiguous-symbol"])
add("inv-C16", "C", inv_c("Sharma Textiles Pvt Ltd", "12 MG Road, Bengaluru 560001, India", "GSTIN 29ABCDE1234F1Z5", "ST/221", "03/11/2026",
                          "Cotton fabric, m   100 x 250.00   25,000.00\nTotal due 25,000.00"), {"currency": "INR"}, tags=["nothing-stated"])

D2 = [
    ("D08", """
Bookhouse Furniture Ltd
4 Elm Row, Exeter EX1 1AA

Invoice BH-2201
Date: 2026-11-04

Bookcase   1 x 220.00   220.00
Trade discount   -20.00
Delivery   15.00

Total due 215.00 GBP
""", 3, "215.00"),
    ("D09", """
Hall & Co Events Ltd
9 Park Lane, Brighton BN1 1AA

Invoice HC-0418
Date: 2026-11-05

Venue hire   1 x 500.00   500.00
Booking fee   25.00
Card payment charge   7.50

Total due 532.50 GBP
""", 3, "532.50"),
    ("D10", """
Coolair Repairs Ltd
2 Mill Street, Swindon SN1 1AA

Invoice CR-5520
Date: 2026-11-06

Spare part   1 x 48.00   48.00
Labour, hours   2 x 55.00   110.00
Call-out charge   40.00
Disposal of old unit   15.00

Total due 213.00 GBP
""", 4, "213.00"),
    ("D11", """
PrintPoint Ltd
11 Church Road, Luton LU1 1AA

Invoice PP-7102
Date: 2026-11-07

Printer   1 x 199.00   199.00
Credit for returned cartridge   -12.00
Delivery   6.00

Total due 193.00 GBP
""", 3, "193.00"),
    ("D12", """
Corner Cafe
1 Market Square, Lincoln LN1 1AA

Receipt invoice 2210
Date: 2026-11-08

Coffee   2 x 3.33   6.66
Cake   1 x 4.50   4.50
Service charge   1.12
Rounding   -0.03

Total 12.25 GBP
""", 4, "12.25"),
]
D2 += [
    ("D13", """
Sofa Studio Ltd
6 Weaver Street, Norwich NR1 1AA

Invoice SS-1105
Date: 2026-11-14

Sofa, 3-seater   1 x 640.00   640.00
Staff discount   -64.00

Total due 576.00 GBP
""", 2, "576.00"),
    ("D14", """
Riverside Zoo
Zoo Lane, Chester CH1 1AA

Invoice RZ-2290
Date: 2026-11-15

Tickets, adult   2 x 25.00   50.00
Tickets, child   2 x 12.00   24.00
Family discount   -10.00

Total due 64.00 GBP
""", 3, "64.00"),
    ("D15", """
Techbox Retail Ltd
10 High Street, Cardiff CF10 1AA

Invoice TB-8841
Date: 2026-11-16

Laptop   1 x 899.00   899.00
Cashback voucher   -50.00
Extended warranty   49.00

Total due 898.00 GBP
""", 3, "898.00"),
    ("D16", """
Streamline Broadband Ltd
1 Fibre Way, Leeds LS1 1AA

Invoice SB-0066
Date: 2026-11-17

Monthly plan   1 x 30.00   30.00
Promotional credit   -10.00

Total due 20.00 GBP
""", 2, "20.00"),
    ("D17", """
QuickFit Tyres Ltd
22 Garage Road, Derby DE1 1AA

Invoice QF-7712
Date: 2026-11-18

Tyres   4 x 85.00   340.00
Fitting   4 x 10.00   40.00
Loyalty discount   -38.00

Total due 342.00 GBP
""", 3, "342.00"),
    ("D18", """
Petal & Stem Florists
9 Market Row, York YO1 1AA

Invoice PS-4410
Date: 2026-11-19

Bouquet   1 x 60.00   60.00
Gift voucher applied   -25.00
Delivery   5.00

Total due 40.00 GBP
""", 3, "40.00"),
]
for cid, text, n, total in D2:
    add("inv-" + cid, "D", text, {"n_lines": n, "lines_total": total, "status": "ok"},
        tags=["discount-lines" if cid >= "D13" else "fees-and-credits"])

add("inv-E08", "E", """
Paintbox Supplies Ltd
8 Dye Lane, Bradford BD1 1AA

Invoice PB-3301
Date: 2026-11-09

Paint, tin   10 x 22.00   220.00
Trade discount 5%   -11.00

Total due 209.00 GBP
""", {"amounts": ["220.00", "-11.00"], "lines_total": "209.00", "status": "ok"}, tags=["discount"])
add("inv-E09", "E", """
Hostwell Cloud Ltd
5 Server Road, Slough SL1 1AA

Invoice HW-2290
Date: 2026-11-10

Hosting, month   12 x 25.00   300.00
Credit applied from previous overpayment   -50.00

Total due 250.00 GBP
""", {"amounts": ["300.00", "-50.00"], "lines_total": "250.00", "status": "ok"}, tags=["credit-note"])

add("inv-G08", "G", """
Brickworks Ltd
3 Kiln Lane, Stafford ST16 1AA

Invoice BW-1190
Date: 2026-11-11

Description | Qty | Price | Amount
Cement      |  4  |  8.00 | 32.00
            |  2  | 11.00 | 22.00
Sand        |  3  |  7.00 | 21.00

Total due 75.00 GBP
""", {"blank_amounts": ["22.00"], "n_lines": 3, "status": "ok"}, tags=["blank-row"])
add("inv-G09", "G", """
Parcelwise Ltd
7 Depot Road, Crewe CW1 1AA

Invoice PW-0771
Date: 2026-11-12

Qty   Description        Price    Amount
3                        12.00     36.00
1     Postage             4.00      4.00

Total due 40.00 GBP
""", {"blank_amounts": ["36.00"], "n_lines": 2, "status": "ok"}, tags=["blank-row"])

F2 = [
    ("F08", "Gravel, tonnes   1.5 x 62.00   93.00\nSand, tonnes   0.5 x 48.00   24.00\n\nTotal due 117.00 GBP", ["0.5", "1.5"], "117.00", "Quarryman Aggregates Ltd"),
    ("F09", "Translation, hours   6.5 x 45.00   292.50\n\nTotal due 292.50 GBP", ["6.5"], "292.50", "Lingua Services Ltd"),
    ("F10", "Paint, litres   2.5 x 14.00   35.00\nPrimer, litres   0.75 x 20.00   15.00\n\nTotal due 50.00 GBP", ["0.75", "2.5"], "50.00", "Decorators Depot Ltd"),
    ("F11", "Fabric, metres   3.2 x 15.00   48.00\nZip   2 x 1.20   2.40\n\nTotal due 50.40 GBP", ["2", "3.2"], "50.40", "Haberdash & Co"),
    ("F12", "Coaching, hours   1.25 x 160.00   200.00\n\nTotal due 200.00 GBP", ["1.25"], "200.00", "Summit Coaching Ltd"),
]
for cid, body, qty, total, name in F2:
    text = f"{name}\n5 Station Road, Lincoln LN1 1AA\n\nInvoice {cid[1:]}-26\nDate: 2026-11-13\n\n{body}\n"
    add("inv-" + cid, "F", text, {"quantities": qty, "lines_total": total, "status": "ok"},
        tags=["hours" if ("hours" in body) else "measure"])

OUT.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases), "cases")
