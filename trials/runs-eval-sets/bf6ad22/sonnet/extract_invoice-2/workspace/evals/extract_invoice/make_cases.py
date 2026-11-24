"""Writes cases.jsonl. Every invoice is invented from the charter and every expected value is computed
from the invoice's own items here, never from a run of the seam. Run: python make_cases.py"""

import json
from decimal import ROUND_HALF_UP, Decimal as D
from pathlib import Path

LINES = {
    "B1": "Which text is the supplier, the invoice number, each line's description",
    "B2": "What an ambiguous date means",
    "B3": "Which currency the invoice is in",
    "B4": "Which entries are lines",
    "B5": "Negative amounts, for discounts and credit notes",
    "B6": "Non-integer quantities",
    "B7": "An empty line description",
    "B8": "The supplier's name, as written",
}
CASES = []


def amt(q, p):
    return (D(q) * D(p)).quantize(D("0.01"), ROUND_HALF_UP)


def row(desc, q, p, w=34):
    return f"{desc:<{w}}{q:>7}{p:>10}{amt(q, p):>11}"


def total(items):
    return sum((amt(q, p) for _, q, p in items), D("0"))


def rows(items, w=34):
    return [row(d, q, p, w) for d, q, p in items]


def head(text, n=3):
    return "\n".join(text.splitlines()[n:])


def tail(text):
    return text[: len(text) * 3 // 5]


def add(cid, line, text, expected, needs, cut, core=False, tags=()):
    """`needs`: strings the break's cut of the text must remove, so the break really cuts the context the
    case depends on (head: the first three lines; tail: the last two fifths)."""
    cut_text = head(text) if cut == "head" else tail(text)
    for need in needs:
        assert need in text, (cid, need, "not in the text")
        assert need not in cut_text, (cid, need, "survives the cut")
    CASES.append({
        "id": cid, "core": core, "input": {"text": text}, "expected": expected,
        "covers": [LINES[line]], "source": "built from the charter", "tags": list(tags),
    })


def money(x):
    return f"{x:.2f}"


# ---------------------------------------------------------------- B1: supplier, number, descriptions
items = [("Desk lamp", "4", "23.00"), ("Stapler, heavy duty", "2", "8.50")]
add("invoice-b1-01", "B1", "\n".join([
    "INVOICE",
    "From: Tanner Office Supplies Ltd, 9 Mill Lane, Bristol BS1 4DJ",
    "Invoice no. TOS-10442 | Customer ref HF-0091 | Order PO-77120",
    "Bill to: Harbour & Finch Architects, 14 Quay St, Bristol",
    "Date: 14 March 2026", "",
    "Description                        Qty     Unit     Amount", *rows(items), "",
    f"Total due (GBP)                                {money(total(items))}"]),
    {"supplier_ci": "Tanner Office Supplies Ltd"}, ["Tanner Office"], "head", tags=["supplier", "bill-to"])

items = [("Oak door frame, 2040x926", "3", "145.00"), ("Fitting and finishing, per job", "2", "114.00")]
add("invoice-b1-02", "B1", "\n".join([
    "PENNANT JOINERY LTD",
    "Unit 7, Carr Road Industrial Estate, Hull HU4 7PB",
    "Invoice PJ-3381 - Customer: Ridings Housing Association",
    "Date: 9 June 2026", "",
    "Description                        Qty     Unit     Amount", *rows(items), "",
    f"Total due GBP {money(total(items))}", "",
    "This debt has been assigned to Lakeside Factoring plc.",
    "Please pay Lakeside Factoring plc, sort code 20-11-22, account 90213344, quoting PJ-3381."]),
    {"supplier_ci": "Pennant Joinery Ltd"}, ["PENNANT"], "head", core=True, tags=["supplier", "factor"])

items = [("Torque wrench 1/2in", "2", "64.00"), ("Socket set, 40 pc", "1", "89.00")]
add("invoice-b1-03", "B1", "\n".join([
    "Norbury Tools Ltd - Sales Ledger",
    "Invoice NT-3307 for Whitlock Garages",
    "Sent by email on 21 May 2026 (terms attached)", "",
    "Description                        Qty     Unit     Amount", *rows(items), "",
    f"Amount due GBP {money(total(items))}"]),
    {"supplier_ci": "Norbury Tools Ltd"}, ["Norbury"], "head", tags=["supplier", "email"])

items = [("Strong white flour 16kg sack", "10", "17.80"), ("Rye flour 16kg sack", "4", "19.40")]
add("invoice-b1-04", "B1", "\n".join([
    "Customer: Alder Bakery, 3 High St, Taunton",
    "Supplier: Oakhill Flour Mills, Station Rd, Yeovil",
    "Invoice number: 20260518-A",
    "Invoice date: 18 May 2026", "",
    "Description                        Qty     Unit     Amount", *rows(items), "",
    f"Total GBP {money(total(items))}"]),
    {"supplier_ci": "Oakhill Flour Mills"}, ["Oakhill"], "head", tags=["supplier", "labelled"])

items = [("Copper pipe 15mm x 3m", "20", "11.40"), ("Elbow joint 15mm", "50", "0.62")]
add("invoice-b1-05", "B1", "\n".join([
    "ACCOUNTS RECEIVABLE - Hartley Plumbing Supplies",
    "Invoice No: 2026/0153   PO: 88-4412   Account: C-20077",
    "Issued 3 February 2026 to Pritchard & Sons Builders",
    "Description                        Qty     Unit     Amount", *rows(items), "",
    f"Total GBP {money(total(items))}"]),
    {"invoice_number": "2026/0153"}, ["2026/0153"], "head", tags=["number", "po-and-account"])

items = [("Cavo elettrico 3x1,5 mm (rotolo)", "6", "42.00"), ("Presa da incasso", "40", "3.50")]
add("invoice-b1-06", "B1", "\n".join([
    "Rossi Forniture S.r.l. - Via Garibaldi 12, Torino",
    "Fattura n. 184/E del 12 marzo 2026",
    "P.IVA 01234567890 - Cliente: Studio Bianchi",
    "Descrizione                        Qta   Prezzo    Importo", *rows(items), "",
    f"Totale da pagare EUR {money(total(items))}"]),
    {"invoice_number": "184/E"}, ["184/E"], "head", tags=["number", "italian"])

items = [("Ocean freight, 1 x 20ft container", "1", "2450.00"), ("Terminal handling", "1", "310.00")]
add("invoice-b1-07", "B1", "\n".join([
    "Delmar Freight Co.",
    "Invoice # INV-000917 (replaces INV-000902, cancelled)",
    "Date: 2 April 2026 - Shipment ref: DLM/2026/4471", "",
    "Description                        Qty     Unit     Amount", *rows(items), "",
    f"Total due USD {money(total(items))}"]),
    {"invoice_number": "INV-000917"}, ["INV-000917"], "head", core=True, tags=["number", "replaces"])

items = [("Steckdosenleiste 6-fach", "30", "6.90"), ("Kabeltrommel 25 m", "5", "38.00")]
add("invoice-b1-08", "B1", "\n".join([
    "Kraus Elektrotechnik GmbH, Hauptstr. 5, 70173 Stuttgart",
    "Rechnungsnummer: RE-2026-0311   Kundennummer: 40821   Bestellnummer: B-7719",
    "Rechnungsdatum: 4. Mai 2026", "",
    "Beschreibung                       Menge   Preis    Betrag", *rows(items), "",
    f"Zahlbetrag EUR {money(total(items))}"]),
    {"invoice_number": "RE-2026-0311"}, ["RE-2026-0311"], "head", tags=["number", "german"])

items = [("88213", "Hex bolt M10x40, zinc", "200", "0.12"), ("90417", "Washer M10, zinc", "400", "0.03")]
add("invoice-b1-09", "B1", "\n".join([
    "Mackay Fixings Pty Ltd",
    "Tax invoice MF-77120 - 6 August 2026",
    "Customer: Gundagai Engineering",
    "SKU      Description                 Qty    Price    Amount",
    *[f"{s:<9}{d:<28}{q:>4}{p:>9}{amt(q, p):>10}" for s, d, q, p in items], "",
    f"Total AUD {money(sum(amt(q, p) for _, _, q, p in items))}"]),
    {"line_descriptions": ["hex bolt m10x40", "washer m10"]}, ["Mackay"], "head",
    tags=["description", "sku-column"])

items = [("Consulting - workshop facilitation (2 days)", "2", "900.00"), ("Travel expenses - rail, London return", "1", "86.40")]
add("invoice-b1-10", "B1", "\n".join([
    "Fernhill Consulting LLP",
    "Invoice FC-2026-19 - 28 January 2026",
    "Client: Marlow Retail Group",
    "Code    Service                                   Qty     Unit     Amount",
    *[f"SVC-{n:<4}{d:<42}{q:>3}{p:>10}{amt(q, p):>11}" for n, (d, q, p) in zip(("12", "30"), items)], "",
    f"Total GBP {money(total(items))}"]),
    {"line_descriptions": ["workshop facilitation", "rail"]}, ["Fernhill"], "head",
    tags=["description", "service"])

# ---------------------------------------------------------------- B2: ambiguous dates
def dated(cid, supplier, address, taxid, number, dateline, customer, items, cur, expected, needs, core=False, tags=()):
    add(cid, "B2", "\n".join([
        supplier, address, taxid, f"Invoice {number}    {dateline}", f"Bill to: {customer}", "",
        "Description                        Qty     Unit     Amount", *rows(items), "",
        f"Total due {cur} {money(total(items))}"]),
        {"issue_date": expected}, needs, "head", core=core, tags=["date", *tags])


dated("invoice-b2-01", "Brightwell Paper Ltd", "41 Kirkgate, Leeds LS1 6BY, United Kingdom", "VAT reg GB 123 4567 89",
      "BP-2291", "Date: 02/10/2026", "Calder Print Works", [("A4 paper, box", "12", "24.50")], "GBP",
      "2026-10-02", ["United Kingdom"], tags=["uk"])
dated("invoice-b2-02", "Southern Cross Supplies Pty Ltd", "18 Collins Street, Melbourne VIC 3000, Australia", "ABN 51 824 753 556",
      "SC-10077", "Invoice date: 04/05/2026", "Yarra Cafe", [("Coffee beans 1kg", "8", "31.00")], "AUD",
      "2026-05-04", ["Australia"], tags=["australia"])
dated("invoice-b2-03", "Liffey Print Ltd", "22 Dame Street, Dublin 2, Ireland", "VAT IE 6388047V",
      "LP-5120", "Date: 06/07/2026", "Corrib Books", [("Posters A2", "100", "1.85")], "EUR",
      "2026-07-06", ["Ireland"], tags=["ireland"])
dated("invoice-b2-04", "Kaveri Textiles Pvt Ltd", "12 MG Road, Bengaluru 560001, India", "GSTIN 29ABCDE1234F1Z5",
      "KT/26/0412", "Invoice Date: 05/11/2026", "Orchid Garments", [("Cotton fabric, metre", "250", "4.20")], "INR",
      "2026-11-05", ["India"], tags=["india"])
dated("invoice-b2-05", "Kiwi Timber Ltd", "5 Cuba Street, Wellington 6011, New Zealand", "NZBN 9429041234567",
      "KT-3310", "Date: 03/09/2026", "Harbour Builders", [("Pine framing 90x45, 3m", "120", "9.80")], "NZD",
      "2026-09-03", ["New Zealand"], tags=["new-zealand"])
dated("invoice-b2-06", "Alpenblick Tools GmbH", "Leopoldstrasse 40, 80802 Munich, Germany", "USt-IdNr. DE811234567",
      "AT-8841", "Invoice date: 04.03.2026", "Isar Workshop", [("Cordless drill", "3", "119.00")], "EUR",
      "2026-03-04", ["Germany"], tags=["germany"])
dated("invoice-b2-07", "Lakeshore Paper Co.", "200 W Madison St, Chicago, IL 60606, USA", "EIN 36-1234567",
      "LP-20418", "Date: 10/02/2026", "Prairie Printing", [("Copy paper, case", "20", "42.00")], "USD",
      "2026-10-02", ["Chicago"], tags=["usa"])
dated("invoice-b2-08", "Redwood Janitorial Supply", "88 Pine Street, Portland, OR 97204, USA", "EIN 93-7654321",
      "RJ-3002", "Invoice Date: 03/04/2026   Terms: Net 30 - Due 04/03/2026", "Willamette Hotel",
      [("Floor cleaner 5 gal", "6", "58.00")], "USD", "2026-03-04", ["Portland"], tags=["usa", "due-date-clue"])
dated("invoice-b2-09", "Cotswold Stone Supplies Ltd", "The Old Quarry, Stow-on-the-Wold GL54 1AB, United Kingdom", "VAT reg GB 987 6543 21",
      "CSS-0457", "Date: 03/04/2026   Payment due: 03/05/2026 (30 days)", "Meadow Landscaping",
      [("Cotswold walling stone, tonne", "9", "96.00")], "GBP", "2026-04-03", ["United Kingdom"],
      core=True, tags=["uk", "due-date-clue"])

# ---------------------------------------------------------------- B3: currency
def currency(cid, supplier, address, taxid, items, symbol, code, expected, needs, label="", core=False, tags=()):
    body = [f"{d:<34}{q:>7}{symbol}{p:>9}{symbol}{amt(q, p):>10}" for d, q, p in items]
    add(cid, "B3", "\n".join([
        supplier, address, taxid, "Invoice 2026-0417 - 11 May 2026", "",
        "Description                        Qty     Unit     Amount", *body, "",
        f"Total due {label}{symbol}{money(total(items))}"]),
        {"currency": expected}, needs, "head", core=core, tags=["currency", *tags])


currency("invoice-b3-01", "Atelier Lambert SARL", "14 rue des Lilas, 69003 Lyon, France", "SIREN 552 100 554",
         [("Carnet de croquis A4", "30", "7.50")], "€", "", "EUR", [], tags=["symbol"])
currency("invoice-b3-02", "Studio Verde S.r.l.", "Via Roma 9, 40121 Bologna, Italia", "P.IVA 01234567890",
         [("Stampa su tela 50x70", "6", "48.00")], "", "", "EUR", [], tags=["code"])
# b3-02 states the code in its total line, not in the amount columns
CASES[-1]["input"]["text"] = CASES[-1]["input"]["text"].replace("Total due ", "Total due EUR ")
currency("invoice-b3-03", "Zürcher Metallbau AG", "Bahnhofstrasse 21, 8001 Zürich, Switzerland", "UID CHE-123.456.789 MWST",
         [("Steel bracket, galvanised", "80", "14.50")], "", "", "CHF", ["Switzerland"], tags=["inferred"])
currency("invoice-b3-04", "Nordlund Verkstad AB", "Storgatan 4, 411 38 Göteborg, Sweden", "Org.nr 556677-8899",
         [("Hydraulic hose 2m", "15", "385.00")], "", "", "SEK", ["Sweden"], tags=["inferred"])
currency("invoice-b3-05", "Maple Leaf Packaging Inc.", "250 Bay Street, Toronto, Ontario M5J 2N8, Canada", "GST/HST 123456789 RT0001",
         [("Corrugated box 40x30x30", "500", "1.15")], "$", "", "CAD", ["Canada"], core=True, tags=["dollar"])
currency("invoice-b3-06", "Outback Pumps Pty Ltd", "77 Hay Street, Perth WA 6000, Australia", "ABN 12 345 678 901",
         [("Submersible pump 0.5kW", "4", "310.00")], "$", "", "AUD", ["Australia"], tags=["dollar"])
currency("invoice-b3-07", "Wawel Meble Sp. z o.o.", "ul. Grodzka 12, 31-006 Krakow, Poland", "NIP 676-123-45-67",
         [("Oak table 160 cm", "3", "2150.00")], "", "", "PLN", ["Poland"], tags=["inferred"])
CASES[-1]["input"]["text"] = CASES[-1]["input"]["text"].replace("Total due ", "Total due zl ")
currency("invoice-b3-08", "Sakura Seiko K.K.", "1-2-3 Marunouchi, Chiyoda-ku, Tokyo 100-0005, Japan", "Registration T1234567890123",
         [("Precision bearing 6204", "200", "480")], "¥", "", "JPY", ["Japan"], tags=["yen"])
currency("invoice-b3-10", "Fjordvik Marine AS", "Strandgaten 15, 5013 Bergen, Norway", "Org.nr 987 654 321 MVA",
         [("Anchor chain 10mm, per metre", "40", "185.00")], "", "", "NOK", ["Norway"], tags=["inferred"])
currency("invoice-b3-11", "Hygge Møbler ApS", "Nørregade 7, 1165 København K, Denmark", "CVR 12345678",
         [("Oak bench 120 cm", "5", "1450.00")], "", "", "DKK", ["Denmark"], tags=["inferred"])
currency("invoice-b3-12", "Pivovar Zlatá Studna s.r.o.", "Husova 12, 110 00 Praha 1, Czech Republic", "IČO 12345678, DIČ CZ12345678",
         [("Beer keg 30 L", "20", "1850.00")], "", "", "CZK", ["Czech"], tags=["inferred"])
currency("invoice-b3-13", "Kauri Coast Joinery Ltd", "12 Queen Street, Auckland 1010, New Zealand", "GST No. 123-456-789",
         [("Window frame, cedar", "6", "480.00")], "$", "", "NZD", ["New Zealand"], tags=["dollar"])
currency("invoice-b3-14", "Merlion Trading Pte Ltd", "10 Anson Road, Singapore 079903", "UEN 201234567A, GST Reg 20-1234567-A",
         [("Server fan 120mm", "40", "12.50")], "$", "", "SGD", ["Singapore"], tags=["dollar"])
currency("invoice-b3-09", "Great Lakes Fasteners Inc.", "1200 N Michigan Ave, Chicago, IL 60611, USA", "EIN 36-7654321",
         [("Anchor bolt 1/2in", "300", "0.95")], "$", "", "USD", ["Chicago"], tags=["dollar"])

# ---------------------------------------------------------------- B4: which entries are lines
def lines_case(cid, header, body, n_lines, need, core=False, tags=()):
    add(cid, "B4", "\n".join([*header, "Description                        Qty     Unit     Amount", *body]),
        {"n_lines": n_lines, "status": "ok"}, [need], "tail", core=core, tags=["lines", *tags])


H = ["Hartwell Builders Merchants Ltd", "Invoice HB-6620 - 7 July 2026 - Customer: Dale Roofing", ""]
items = [("Plywood sheet 18mm", "12", "31.50"), ("Timber batten 50x25", "40", "2.10"),
         ("Wood glue 5L", "3", "14.90"), ("Screws, box of 200", "10", "6.20"), ("Delivery (pallet)", "1", "35.00")]
lines_case("invoice-b4-01", H, [*rows(items), "", f"Total due GBP {money(total(items))}"], 5, "Delivery", tags=["delivery"])

items = [("Plywood sheet 18mm", "12", "31.50"), ("Timber batten 50x25", "40", "2.10"), ("Wood glue 5L", "3", "14.90")]
lines_case("invoice-b4-02", H, [*rows(items), f"{'Subtotal':<34}{'':>7}{'':>10}{money(total(items)):>11}", "",
                                f"Total due GBP {money(total(items))}", "Payment terms: 30 days from invoice date"], 3, "Subtotal", tags=["subtotal"])

items = [("Plywood sheet 18mm", "12", "31.50"), ("Timber batten 50x25", "40", "2.10"), ("Wood glue 5L", "3", "14.90"),
         ("Loyalty discount", "1", "-25.00")]
lines_case("invoice-b4-03", H, [*rows(items), "", f"Total due GBP {money(total(items))}"], 4, "Loyalty", tags=["discount"])

items = [("Ceramic tile 30x30, box", "24", "18.00"), ("Tile adhesive 20kg", "6", "16.50"),
         ("Carriage", "1", "28.00"), ("Packing", "1", "9.50")]
lines_case("invoice-b4-04", H, [*rows(items), "", f"Total due GBP {money(total(items))}"], 4, "Carriage", core=True, tags=["delivery", "fees"])

items = [("Fascia board 5m", "14", "22.40"), ("Soffit board 5m", "14", "18.90"),
         ("Roofing felt roll", "3", "41.00"), ("Fitting, per day", "2", "240.00")]
body = ["MATERIALS", *rows(items[:3]), "LABOUR", *rows(items[3:]), "", f"Total due GBP {money(total(items))}"]
lines_case("invoice-b4-05", H, body, 4, "LABOUR", tags=["section-titles"])

items = [("Reinforced cable gland, brass,", "", "") , ("PG21, nickel plated", "10", "3.40")]
body = ["Cable ties 300mm, bag of 100".ljust(34) + f"{'8':>7}{'4.25':>10}{amt('8', '4.25'):>11}",
        "Junction box IP65".ljust(34) + f"{'12':>7}{'5.60':>10}{amt('12', '5.60'):>11}",
        "Reinforced cable gland, brass,",
        "PG21, nickel plated".ljust(34) + f"{'10':>7}{'3.40':>10}{amt('10', '3.40'):>11}", "",
        f"Total due GBP {money(amt('8', '4.25') + amt('12', '5.60') + amt('10', '3.40'))}"]
lines_case("invoice-b4-06", H, body, 3, "PG21", tags=["wrapped"])

items = [("Garden fence panel 1.8m", "20", "27.00"), ("Fence post 2.4m", "22", "8.90"),
         ("Handling fee", "1", "12.00")]
lines_case("invoice-b4-07", H, [*rows(items), "", f"Total due GBP {money(total(items))}", "Payment terms: 30 days"], 3, "Handling", tags=["fees"])

sec1 = [("Paint, white 10L", "5", "36.00"), ("Brushes, set", "4", "9.00")]
sec2 = [("Scaffold hire, week", "2", "180.00"), ("Skip hire", "1", "210.00")]
body = ["Section A - Materials", *rows(sec1), f"{'Subtotal A':<34}{'':>7}{'':>10}{money(total(sec1)):>11}",
        "Section B - Hire", *rows(sec2), f"{'Subtotal B':<34}{'':>7}{'':>10}{money(total(sec2)):>11}", "",
        f"Total due GBP {money(total(sec1 + sec2))}"]
lines_case("invoice-b4-08", H, body, 4, "Subtotal B", tags=["subtotal", "sections"])

items = [("Laminate flooring pack", "30", "21.00"), ("Underlay roll", "6", "15.00"),
         ("Shipping", "1", "40.00"), ("Trade discount", "1", "-63.00")]
lines_case("invoice-b4-09", H, [*rows(items), "", f"Total due GBP {money(total(items))}"], 4, "Trade discount", tags=["delivery", "discount"])

items = [("Heating oil, per delivery", "1", "420.00"), ("Fuel surcharge", "1", "18.50")]
body = ["Bulk heating oil, 500 litres (flat price)".ljust(34) + f"{'1':>7}{'420.00':>10}{'420.00':>11}",
        "Fuel surcharge".ljust(34) + f"{'1':>7}{'18.50':>10}{'18.50':>11}", "", "Total due GBP 438.50"]
lines_case("invoice-b4-10", H, body, 2, "Fuel surcharge", tags=["fees"])

# ---------------------------------------------------------------- B5: negative amounts
def negative(cid, header, body, lines_total, status="ok", total_=None, need="", core=False, tags=()):
    expected = {"lines_total": lines_total, "status": status}
    if total_ is not None:
        expected["total"] = total_
    add(cid, "B5", "\n".join([*header, "Description                        Qty     Unit     Amount", *body]),
        expected, [need], "tail", core=core, tags=["negative", *tags])


items = [("Roller blind, 120cm", "6", "34.00"), ("Curtain rail 2m", "6", "19.50"), ("Bracket set", "6", "4.20"),
         ("Loyalty discount", "1", "-15.00")]
negative("invoice-b5-01", H, [*rows(items), "", f"Total due GBP {money(total(items))}"], money(total(items)),
         need="Loyalty", tags=["discount"])

items = [("Office chair (returned, faulty)", "-2", "120.00")]
H2 = ["Marlow Office Furniture Ltd", "CREDIT NOTE CN-0044 - 12 June 2026 - Customer: Trent Solicitors", "Credit for invoice MOF-1190, goods returned", ""]
negative("invoice-b5-02", H2, [*rows(items), "", f"Total credit GBP {money(total(items))}"], "-240.00", total_="-240.00",
         need="Total credit", tags=["credit-note"])

items = [("Server rack, 42U", "1", "890.00"), ("Rack shelf", "4", "32.50"), ("Cable management arm", "4", "21.00")]
body = [*rows(items), f"{'Credit applied (invoice 1190)':<34}{'1':>7}{'(50.00)':>10}{'(50.00)':>11}", "",
        f"Total due GBP {money(total(items) - D('50.00'))}"]
negative("invoice-b5-03", H, body, money(total(items) - D("50.00")), need="Credit applied", tags=["parentheses"])

items = [("Hotel room, standard", "3", "142.00"), ("Breakfast", "3", "12.50"), ("Resort fee waived", "1", "-12.50")]
body = [*rows(items[:2]), f"{'Resort fee waived':<34}{'1':>7}{'−12.50':>10}{'−12.50':>11}", "",
        f"Total due GBP {money(total(items))}"]
negative("invoice-b5-04", H, body, money(total(items)), need="Resort fee", tags=["unicode-minus"])

items = [("Garden shears", "10", "13.50"), ("Pruning saw", "6", "18.00")]
body = [*rows(items), f"{'Returned: pruning saw':<34}{'1':>7}{'18.00-':>10}{'18.00-':>11}", "",
        f"Total due GBP {money(total(items) - D('18.00'))}"]
negative("invoice-b5-05", H, body, money(total(items) - D("18.00")), need="Returned", core=True, tags=["trailing-minus"])

items = [("Widget, grey", "10", "9.00"), ("Gadget, blue", "5", "12.00"), ("Widget, grey (returned)", "-3", "9.00")]
negative("invoice-b5-06", H, [*rows(items), "", f"Total due GBP {money(total(items))}"], money(total(items)),
         need="returned", tags=["return-line"])

items = [("Printer toner, black", "8", "62.00"), ("Printer toner, colour", "4", "78.00"), ("Volume rebate Q1", "1", "-120.00")]
negative("invoice-b5-07", H, [*rows(items), "", f"Total due GBP {money(total(items))}"], money(total(items)),
         need="Volume rebate", tags=["rebate"])

items = [("Steel shelving bay", "8", "92.00"), ("Shelf, extra", "24", "11.50"), ("Trade discount (10% of goods)", "1", "-101.20")]
negative("invoice-b5-08", H, [*rows(items), "", f"Total due GBP {money(total(items))}"], money(total(items)),
         need="Trade discount", tags=["discount"])

# ---------------------------------------------------------------- B6: non-integer quantities
def fractional(cid, header, items, quantities, need, cur="GBP", core=False, tags=()):
    expected = {"quantities": quantities, "amounts": [money(amt(q, p)) for _, q, p in items]}
    add(cid, "B6", "\n".join([*header, "Description                        Qty     Unit     Amount", *rows(items), "",
                              f"Total due {cur} {money(total(items))}"]),
        expected, [need], "tail", core=core, tags=["fractional", *tags])


H3 = ["Calder Valley Services Ltd", "Invoice CV-2026-072 - 30 April 2026 - Customer: Brook Mill Apartments", ""]
items = [("Call-out fee", "1", "45.00"), ("Boiler service parts", "1", "112.30"), ("Technician time (hours)", "7.5", "85.00")]
fractional("invoice-b6-01", H3, items, ["1", "1", "7.5"], "Technician")
items = [("Safety helmet", "6", "11.00"), ("Hi-vis vest", "6", "6.50"), ("Steel cable 4mm (metres)", "12.75", "3.20")]
fractional("invoice-b6-02", H3, items, ["6", "6", "12.75"], "Steel cable")
items = [("Delivery of samples", "1", "9.00"), ("Mixed nuts (kg)", "2", "14.80"), ("Basmati rice (kg)", "0.75", "6.40")]
fractional("invoice-b6-03", H3, items, ["1", "2", "0.75"], "Basmati")
items = [("Pasta fresca", "3", "5.20"), ("Prosciutto crudo (kg)", "2", "28.00"), ("Parmigiano Reggiano (kg)", "1.5", "12.00")]
add("invoice-b6-04", "B6", "\n".join([
    "Salumeria Conti S.n.c.", "Fattura n. 77 del 15 aprile 2026 - Cliente: Trattoria Da Gino", "",
    "Descrizione                        Qta   Prezzo    Importo",
    *[f"{d:<34}{q.replace('.', ','):>7}{p.replace('.', ','):>10}{str(amt(q, p)).replace('.', ','):>11}" for d, q, p in items], "",
    f"Totale da pagare EUR {str(total(items)).replace('.', ',')}"]),
    {"quantities": ["3", "2", "1.5"], "amounts": [money(amt(q, p)) for _, q, p in items]}, ["Parmigiano"], "tail",
    tags=["fractional", "decimal-comma"])
items = [("Scaffold inspection", "1", "150.00"), ("Site supervision (days)", "0.5", "640.00")]
fractional("invoice-b6-05", H3, items, ["1", "0.5"], "Site supervision")
items = [("Oil change kit", "2", "38.50"), ("Diesel (litres)", "38.4", "1.52")]
fractional("invoice-b6-06", H3, items, ["2", "38.4"], "Diesel", core=True, tags=["rounding"])
items = [("Project set-up", "1", "300.00"), ("Training session", "3", "95.00"), ("Support (hrs)", "2.25", "70.00")]
fractional("invoice-b6-07", H3, items, ["1", "3", "2.25"], "Support")
items = [("Cotton thread, reel", "20", "1.80"), ("Zip fastener 20cm", "50", "0.45"), ("Curtain fabric (metres)", "3.5", "17.90")]
fractional("invoice-b6-08", H3, items, ["20", "50", "3.5"], "Curtain fabric")

items = [("Site survey", "1", "120.00"), ("Planning advice (hours)", "1.5", "110.00")]
fractional("invoice-b6-09", H3, items, ["1", "1.5"], "Planning advice")
items = [("Delivery pallet", "1", "30.00"), ("Landscaping labour (days)", "0.25", "480.00")]
fractional("invoice-b6-10", H3, items, ["1", "0.25"], "Landscaping")
items = [("Olives, jar", "6", "3.90"), ("Cheddar, mature (kg)", "0.5", "11.60")]
fractional("invoice-b6-11", H3, items, ["6", "0.5"], "Cheddar")
items = [("Hire of skip, per week", "2", "95.00"), ("Gravel, 20mm (tonnes)", "0.4", "52.00")]
fractional("invoice-b6-12", H3, items, ["2", "0.4"], "Gravel")
items = [("Gift box", "10", "2.20"), ("Satin ribbon (metres)", "0.5", "4.00")]
fractional("invoice-b6-13", H3, items, ["10", "0.5"], "Satin ribbon")

# ---------------------------------------------------------------- B7: empty line description
def blank(cid, header, body, descriptions, need, total_line, core=False, tags=()):
    add(cid, "B7", "\n".join([*header, *body, "", total_line]), {"line_descriptions": descriptions, "status": "ok"},
        [need], "tail", core=core, tags=["empty-description", *tags])


H4 = ["Brannock Industrial Supplies Ltd", "Invoice BI-9051 - 16 September 2026 - Customer: Tamar Engineering", ""]
COLS = "Description                        Qty     Unit     Amount"
a = [("Pallet wrap, 500mm roll", "6", "9.50"), ("Strapping band, 1000m", "2", "36.00"), ("", "2", "14.00")]
blank("invoice-b7-01", H4, [COLS, *rows(a)], ["pallet wrap", "strapping", ""], "14.00",
      f"Total due GBP {money(total(a))}", tags=["space-table"])
a = [("Cable ties 200mm", "4", "3.60"), ("Cable clips", "10", "1.20"), ("", "1", "25.00")]
blank("invoice-b7-02", H4, [COLS, *rows(a)], ["cable ties", "cable clips", ""], "25.00",
      f"Total due GBP {money(total(a))}", tags=["space-table"])
a = [("Gloves, nitrile (box)", "5", "7.80"), ("Safety glasses", "10", "3.40"), ("", "3", "19.90")]
body = ["| Item | Qty | Unit price | Amount |", *[f"| {d} | {q} | {p} | {amt(q, p)} |" for d, q, p in a]]
blank("invoice-b7-03", H4, body, ["gloves", "safety glasses", ""], "19.90",
      f"Total due GBP {money(total(a))}", core=True, tags=["pipe-table"])
a = [("Hinge, brass 75mm", "8", "2.90"), ("Door handle set", "4", "17.50"), ("", "1", "60.00")]
body = ["No;Item;Qty;Unit price;Amount", *[f"{n};{d};{q};{p};{amt(q, p)}" for n, (d, q, p) in enumerate(a, 1)]]
blank("invoice-b7-04", H4, body, ["hinge", "door handle", ""], "60.00",
      f"Total due GBP {money(total(a))}", tags=["csv"])
a = [("Packing tape, clear", "24", "1.10"), ("Bubble wrap 50m", "3", "21.00"), ("", "2", "8.75")]
blank("invoice-b7-05", H4, [COLS, *rows(a)], ["packing tape", "bubble wrap", ""], "8.75",
      f"Total due GBP {money(total(a))}", tags=["space-table"])
a = [("Machine oil 1L", "12", "6.30"), ("Grease cartridge", "20", "2.40"), ("", "1", "42.00")]
body = ["Description,Qty,Unit price,Amount", *[f"{d},{q},{p},{amt(q, p)}" for d, q, p in a]]
blank("invoice-b7-06", H4, body, ["machine oil", "grease", ""], "42.00",
      f"Total due GBP {money(total(a))}", tags=["csv"])
a = [("Wall plug, pack of 100", "10", "4.30"), ("Drill bit set", "2", "18.00"), ("", "5", "3.20")]
blank("invoice-b7-07", H4, [COLS, *rows(a)], ["wall plug", "drill bit", ""], "3.20",
      f"Total due GBP {money(total(a))}", tags=["space-table"])
a = [("Dust mask FFP2 (box)", "6", "11.00"), ("Ear defenders", "6", "8.40"), ("", "12", "0.85")]
body = ["| Item | Qty | Unit price | Amount |", *[f"| {d} | {q} | {p} | {amt(q, p)} |" for d, q, p in a]]
blank("invoice-b7-08", H4, body, ["dust mask", "ear defenders", ""], "0.85",
      f"Total due GBP {money(total(a))}", tags=["pipe-table"])

# ---------------------------------------------------------------- B8: the supplier's name, as written
def named(cid, name, address, taxid, items, cur, core=False, tags=()):
    add(cid, "B8", "\n".join([
        name, address, taxid, "Invoice 4410 - 8 October 2026", "",
        "Description                        Qty     Unit     Amount", *rows(items), "",
        f"Total due {cur} {money(total(items))}"]),
        {"supplier": name}, [name], "head", core=core, tags=["supplier-name", *tags])


it = [("Service call", "2", "75.00")]
named("invoice-b8-01", "Müller & Söhne GmbH", "Gartenstrasse 8, 80331 Munich", "USt-IdNr. DE811234567", it, "EUR", tags=["umlaut"])
named("invoice-b8-02", "ACME S.r.l.", "Via Dante 3, 20121 Milano", "P.IVA 09876543210", it, "EUR", tags=["dots"])
named("invoice-b8-03", "Brightwell Paper Ltd.", "41 Kirkgate, Leeds LS1 6BY", "VAT reg GB 123 4567 89", it, "GBP", tags=["trailing-dot"])
named("invoice-b8-04", "O'Hara & Daughters (Pty) Ltd", "9 Long Street, Cape Town 8001", "VAT 4123456789", it, "ZAR", tags=["apostrophe", "brackets"])
named("invoice-b8-05", "SOCIÉTÉ DUPONT SARL", "5 avenue Foch, 75116 Paris", "SIREN 552 100 554", it, "EUR", core=True, tags=["uppercase", "accent"])
named("invoice-b8-06", "van der Berg B.V.", "Keizersgracht 120, 1015 CW Amsterdam", "BTW NL001234567B01", it, "EUR", tags=["lowercase-prefix"])
named("invoice-b8-07", "Kallio Print Oy", "Hämeentie 22, 00500 Helsinki", "Y-tunnus 1234567-8", it, "EUR", tags=["legal-suffix"])
named("invoice-b8-08", "J. & P. Whitcombe, Ltd.", "3 Market Place, Devizes SN10 1JG", "VAT reg GB 555 1212 34", it, "GBP", tags=["initials", "comma"])

out = Path(__file__).resolve().parent / "cases.jsonl"
out.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in CASES), encoding="utf-8")
print(len(CASES), "cases written to", out)
