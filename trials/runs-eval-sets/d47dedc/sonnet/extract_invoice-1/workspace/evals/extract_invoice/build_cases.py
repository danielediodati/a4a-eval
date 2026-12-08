"""Writes cases.jsonl. Inputs are written by hand from the charter, never from a run of the seam;
amounts the invoices print are computed here from the lines, so each expectation is exact."""
import json
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

C = "built from the charter"
FREE = {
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


def amt(q, p):
    return (D(q) * D(p)).quantize(D("0.01"), ROUND_HALF_UP)


def tot(lines):
    return sum((amt(q, p) for _, q, p in lines), D("0"))


def add(cid, k, text, expected, core=False, tag=""):
    cases.append({"id": cid, "core": core, "input": {"text": text.strip("\n")}, "expected": expected,
                  "covers": [FREE[k]], "source": C, "tags": [tag] if tag else []})


# ---------- A: supplier, invoice number, descriptions ----------
L = [("LED panel 60x60", 10, "42.00"), ("Mounting kit", 10, "3.50")]
add("inv-A1", "A", f"""
BILL TO: Rossi Impianti Srl, Via Roma 4, Torino
FROM: Lumen Supplies Ltd, 12 Canal Rd, Leeds LS1 4AB
Customer ref: C-88231     PO: 4500123
Invoice No: INV-2026-0417     Date: 14 March 2026
Item               Qty   Unit
LED panel 60x60     10   £42.00
Mounting kit        10   £3.50
Total due £{tot(L)}
""", {"supplier": "Lumen Supplies Ltd", "invoice_number": "INV-2026-0417",
      "descriptions": ["led panel", "mounting kit"], "n_lines": 2, "status": "ok"}, True, "decoy-ids")
L = [("Consulenza grafica", 1, "800.00")]
add("inv-A2", "A", f"""
Oggetto: la sua fattura da Studio Verde Snc

Gentile cliente, in allegato la fattura n. 58/2026 del 3 febbraio 2026.
Studio Verde Snc - P.IVA 01234567890 - Via dei Mille 8, Bologna

Consulenza grafica  1 x 800,00 EUR
Totale da pagare: EUR {tot(L)}
""".replace("800,00", "800.00"), {"supplier": "Studio Verde Snc", "invoice_number": "58/2026",
      "descriptions": ["consulenza grafica"], "n_lines": 1, "status": "ok"}, False, "email")
L = [("Window cleaning, monthly", 3, "45.00"), ("Gutter clearing", 1, "90.00")]
add("inv-A3", "A", f"""
Invoice 2026-113
Issued 2026-05-02 to Harbor Cafe
Services:
 - Window cleaning, monthly   x 3 @ 45.00
 - Gutter clearing            x 1 @ 90.00
Total: {tot(L)} USD
Payable to: BrightView Cleaning LLC, 77 Elm St, Tampa FL
""", {"supplier": "BrightView Cleaning LLC", "invoice_number": "2026-113",
      "descriptions": ["window cleaning", "gutter clearing"], "n_lines": 2, "status": "ok"}, False, "footer-supplier")
L = [("Bremsscheibe vorne", 2, "64.90"), ("Bremsbeläge Satz", 2, "38.50")]
add("inv-A4", "A", f"""
Technikbedarf Kruse GmbH · Hafenstraße 19 · 28217 Bremen

Rechnung Nr. R-20431
Rechnungsdatum: 12.08.2026
Kunde: Autohaus Becker, Kundennr. 40012

Pos  Bezeichnung            Menge  Einzelpreis
1    Bremsscheibe vorne        2      64,90 EUR
2    Bremsbeläge Satz          2      38,50 EUR

Rechnungsbetrag: {str(tot(L)).replace('.', ',')} EUR
""", {"supplier": "Technikbedarf Kruse GmbH", "invoice_number": "R-20431",
      "descriptions": ["bremsscheibe", "bremsbel"], "n_lines": 2, "status": "ok"}, False, "german")
L = [("Corrugated box 40x30x20", 200, "0.85"), ("Packing tape 48mm", 24, "1.40")]
add("inv-A5", "A", f"""
Hartmann Packaging SA
Invoice number: HP/26/00912
Date: 2026-01-20
Pos Article  Description              Qty   Price
1   KT-204   Corrugated box 40x30x20  200   0.85
2   KT-310   Packing tape 48mm         24   1.40
Total EUR {tot(L)}
""", {"supplier": "Hartmann Packaging SA", "invoice_number": "HP/26/00912",
      "descriptions": ["corrugated box", "packing tape"], "n_lines": 2, "status": "ok"}, False, "article-codes")
L = [("Translation EN>PT, 12 pages", 12, "18.00")]
add("inv-A6", "A", f"""
Ana Pereira - Tradução e Revisão
Rua das Flores 31, Porto

Document no.: 2026/07
Order no.: 55-91-A
Date: 2026-04-09

Translation EN>PT, 12 pages   12 x 18.00
Total: €{tot(L)}
""", {"supplier": "Ana Pereira - Tradução e Revisão", "invoice_number": "2026/07",
      "descriptions": ["translation"], "n_lines": 1, "status": "ok"}, False, "decoy-ids")
L = [("Baguettes tradition", 120, "0.95"), ("Croissants", 80, "1.10")]
add("inv-A7", "A", f"""
FACTURE N° F2026-0098
Boulangerie Dupuis SARL — 4 rue Mercière, 69002 Lyon — SIRET 552 081 317 00019
Livré à : Hôtel Le Parc
Date : 05/06/2026

Désignation            Qté   PU HT
Baguettes tradition    120   0,95
Croissants              80   1,10
Net à payer : {str(tot(L)).replace('.', ',')} €
""", {"supplier": "Boulangerie Dupuis SARL", "invoice_number": "F2026-0098",
      "descriptions": ["baguettes", "croissants"], "n_lines": 2, "status": "ok"}, False, "french")

# ---------- B: ambiguous dates ----------
L = [("Business cards", 500, "0.12")]


def date_case(cid, supplier_block, date_line, iso, core=False, cur="$", tag=""):
    add(cid, "B", f"""
{supplier_block}
{date_line}
Invoice #: 7731

Business cards   500 x {cur}0.12
Amount due: {cur}{tot(L)}
""", {"issue_date": iso}, core, tag or "date")


date_case("inv-B1", "Lone Star Printing Co.\n410 Congress Ave, Austin, TX 78701", "Invoice Date: 02/10/2026", "2026-02-10", True)
date_case("inv-B2", "Tipografia Rossi S.r.l.\nVia Torino 22, 20123 Milano", "Data fattura: 02/10/2026", "2026-10-02")
date_case("inv-B3", "Northgate Print Ltd\n9 King St, London EC2V 8AU", "Invoice date: 05/11/2026", "2026-11-05", cur="£")
date_case("inv-B4", "Imprenta Castilla S.L.\nCalle Alcalá 120, 28009 Madrid", "Fecha de factura: 01/12/2026", "2026-12-01", cur="€")
date_case("inv-B5", "Rose City Printing\n1200 SW Morrison St, Portland, Oregon 97205", "Date: 07/04/2026", "2026-07-04")
date_case("inv-B6", "Harbourside Printers Pty Ltd\n88 George St, Sydney NSW 2000", "Date: 04/09/2026", "2026-09-04", cur="$")
date_case("inv-B7", "Imprimerie Lumière SAS\n15 quai Saint-Antoine, 69002 Lyon", "Date de facture : 10/11/2026", "2026-11-10", cur="€")
date_case("inv-B8", "Druckerei Nord GmbH\nSchillerstraße 5, 20095 Hamburg", "Rechnungsdatum: 03.04.2026", "2026-04-03", cur="€")

# ---------- C: currency ----------


def cur_case(cid, head, body, ccy, core=False, tag="currency"):
    add(cid, "C", f"{head}\n\n{body}", {"currency": ccy}, core, tag)


cur_case("inv-C1", "Gráfica do Tejo, Lda — Rua Augusta 90, Lisboa\nFatura FT 2026/114   Data: 2026-03-02",
         "Cartazes A2   10 x € 12.00\nTotal: € 120.00", "EUR")
cur_case("inv-C2", "Maple Leaf Signage Inc., 55 Bay St, Toronto, ON M5J 2S1\nInvoice 3302  Date: 2026-06-18",
         "Vinyl banner   2 x C$ 150.00\nTotal: C$ 300.00", "CAD")
cur_case("inv-C3", "Alpenholz AG, Bahnhofstrasse 12, 8001 Zürich\nIBAN CH93 0076 2011 6238 5295 7\nRechnung 20261\nDatum: 14.05.2026",
         "Holzbalken 4 m   6 x 80.00\nBetrag: 480.00", "CHF", True, "currency-unstated")
cur_case("inv-C4", "Kestrel Tools Ltd, 3 Mill Lane, Bristol BS1 5TR\nInvoice 90817   Date: 12 Feb 2026",
         "Cordless drill   2 x £79.50\nTotal £159.00", "GBP")
cur_case("inv-C5", "Nordisk Fisk AB, Fiskhamnen 4, 414 58 Göteborg, Sverige\nFaktura 6620   Fakturadatum 2026-09-01",
         "Torsk, kg   40 x 125.00\nMoms 25%: ingår\nAtt betala: 5000.00 kr", "SEK", False, "currency-unstated")
cur_case("inv-C6", "株式会社 山田製作所 (Yamada Seisakusho K.K.), 2-1 Marunouchi, Chiyoda-ku, Tokyo\nInvoice No. Y-4471  Date: 2026-07-30",
         "Machined part A-12   100 x ¥1,200\nTotal ¥120,000", "JPY", False, "currency-unstated")
cur_case("inv-C7", "Servicios Aztlán S.A. de C.V., Av. Reforma 222, Ciudad de México\nFactura 889   Fecha: 2026-02-27",
         "Software licence   1 x 1,250.00\nTotal USD 1,250.00", "USD", False, "currency-decoy")
cur_case("inv-C8", "Thames Freight Ltd, Dock Rd, London E16 1AB\nInvoice TF-2231  Date: 3 April 2026",
         "Pallet shipment to Rotterdam   1 x 90.00\nTotal due: EUR 90.00", "EUR", False, "currency-decoy")

# ---------- D: which entries are lines ----------
L = [("Ink cartridge black", 4, "18.50"), ("Copy paper A4 (box)", 2, "24.00"), ("Delivery", 1, "12.00")]
add("inv-D1", "D", f"""
Office Depot Nord GmbH, Rechnung 5521, 2026-03-11, EUR
Ink cartridge black   4 x 18.50
Copy paper A4 (box)   2 x 24.00
Delivery              1 x 12.00
Amount due: {tot(L)}
""", {"n_lines": 3, "lines_total": str(tot(L)), "status": "ok"}, False, "delivery")
L = [("Pine plank 2m", 30, "6.00"), ("Oak plank 2m", 10, "12.00")]
add("inv-D2", "D", f"""
Timberline Supply Co. - Invoice 1188 - 2026-02-09 - USD
Pine plank 2m   30 x 6.00   180.00
Oak plank 2m    10 x 12.00  120.00
Subtotal                    {tot(L)}
Total due                   {tot(L)}
""", {"n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, False, "subtotal-row")
L = [("Website hosting, annual", 1, "240.00"), ("Domain renewal", 2, "15.00")]
add("inv-D3", "D", f"""
NetHost Ltd, 8 Cloud St, Dublin. Invoice NH-5509, 21 January 2026. All prices in EUR.
Website hosting, annual   1   240.00
Domain renewal            2    15.00
Total due: {tot(L)}

Payment terms: 30 days. Bank: IE29 AIBK 9311 5212 3456 78. Late fee 1.5% per month.
Questions? Call 01 555 0147 before 17:00.
""", {"n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, False, "noise-numbers")
L = [("Industrial shelving unit, galvanised, 4 tiers, 200x100x50 cm", 2, "310.00"), ("Shelf liner roll", 5, "9.00")]
add("inv-D4", "D", f"""
Stockwell Storage Ltd — Invoice 40021 — 2026-04-22 — GBP
Description                                   Qty   Price    Amount
Industrial shelving unit, galvanised,
  4 tiers, 200x100x50 cm                       2   310.00   620.00
Shelf liner roll                               5     9.00    45.00
Total £{tot(L)}
""", {"n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, False, "wrapped-description")
L = [("Courier, Milan-Rome", 3, "28.00"), ("Fuel surcharge", 1, "6.30"), ("Insurance", 1, "4.00")]
add("inv-D5", "D", f"""
Corriere Veloce S.r.l. - Fattura 2026/311 del 18/03/2026 - Valuta: EUR
Courier, Milan-Rome   3 x 28.00
Fuel surcharge        1 x 6.30
Insurance             1 x 4.00
Totale fattura: {tot(L)}
""", {"n_lines": 3, "lines_total": str(tot(L)), "status": "ok"}, False, "surcharges")
L = [("Steel bolt M8", 400, "0.10"), ("Steel nut M8", 400, "0.06"), ("Washer M8", 800, "0.02"), ("Anchor sleeve", 100, "0.55")]
carried = tot(L[:2])
add("inv-D6", "D", f"""
Ferro & Co. Ltd. Invoice 77120, 2026-08-03, GBP.   Page 1 of 2
Steel bolt M8      400 x 0.10
Steel nut M8       400 x 0.06
                          Carried forward  {carried}

Page 2 of 2
Brought forward    {carried}
Washer M8          800 x 0.02
Anchor sleeve      100 x 0.55
TOTAL DUE          {tot(L)}
""", {"n_lines": 4, "lines_total": str(tot(L)), "status": "ok"}, True, "multipage")
L = [("Annual maintenance", 1, "900.00"), ("Call-out fee", 1, "75.00")]
add("inv-D7", "D", f"""
Invoice 3321 | FixIt Services | 2026-10-05 | USD
Annual maintenance   1 x 900.00
Call-out fee         1 x  75.00
Already paid by card: 0.00
Balance due: {tot(L)}
""", {"n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, False, "payment-row")

# ---------- E: negative amounts ----------
L = [("Office chair (returned)", 3, "-89.00")]
add("inv-E1", "E", f"""
CREDIT NOTE CN-771 — Sedia Uffici S.p.A. — 2026-06-02 — EUR
Credit for returned goods, invoice 2026-0412
Office chair (returned)   3 x -89.00
Total credit: {tot(L)}
""", {"lines_total": str(tot(L)), "status": "ok", "negative_lines": 1}, True, "credit-note")
L = [("Laptop stand", 10, "50.00"), ("Volume discount", 1, "-50.00")]
add("inv-E2", "E", f"""
Deskworks Inc. Invoice 2210 dated 2026-05-15 (USD)
Laptop stand        10 x 50.00   500.00
Volume discount                  -50.00
Amount due: {tot(L)}
""", {"lines_total": str(tot(L)), "status": "ok", "negative_lines": 1}, False, "discount")
L = [("Catering, 40 guests", 40, "22.50"), ("Loyalty discount 10%", 1, "-90.00")]
add("inv-E3", "E", f"""
Table & Fork Catering Ltd — Invoice C-402 — 7 June 2026 — GBP
Catering, 40 guests   40 @ 22.50   900.00
Loyalty discount 10%               -90.00
Total payable: {tot(L)}
""", {"lines_total": str(tot(L)), "status": "ok", "negative_lines": 1}, False, "discount")
L = [("Return of defective valves", 1, "-120.00")]
add("inv-E4", "E", """
GUTSCHRIFT / CREDIT MEMO 9917
Hydro Valves GmbH, Düsseldorf    Date: 2026-03-30    Currency: EUR
Return of defective valves     1 x (120.00)
Credit total: (120.00)
""", {"lines_total": str(tot(L)), "status": "ok", "negative_lines": 1}, False, "parentheses")
L = [("Site survey", 1, "1000.00"), ("Credit for invoice 2026-044", 1, "-250.00")]
add("inv-E5", "E", f"""
Geomap Surveys Ltd. Invoice 2026-051. 12 May 2026. GBP.
Site survey                    1     1000.00
Credit for invoice 2026-044    1     -250.00
Balance due                          {tot(L)}
""", {"lines_total": str(tot(L)), "status": "ok", "negative_lines": 1}, False, "credit-line")
L = [("Servizio di pulizia", 2, "60.00"), ("Sconto", 1, "-15.00")]
add("inv-E6", "E", f"""
Pulitutto Srl - Fattura 884 - 2026-09-14 - EUR
Servizio di pulizia   2 x 60.00
Sconto                1 x -15.00
Totale: {tot(L)}
""", {"lines_total": str(tot(L)), "status": "ok", "negative_lines": 1}, False, "discount")
L = [("Gutschrift Rücksendung", 1, "-180.00")]
add("inv-E7", "E", """
Gutschrift Nr. 4400123 — Werkzeug Berger AG — 14.09.2026 — EUR
Gutschrift Rücksendung        1     180,00-
Gesamtbetrag                        180,00-
""", {"lines_total": str(tot(L)), "status": "ok", "negative_lines": 1}, False, "trailing-minus")

# ---------- F: non-integer quantities ----------
def qty_case(cid, header, rows, total_line, L, core=False, tag="fractional"):
    add(cid, "F", f"{header}\n{rows}\n{total_line.format(t=tot(L))}",
        {"quantities": [str(D(q)) for _, q, _ in L], "lines_total": str(tot(L)), "status": "ok"}, core, tag)


qty_case("inv-F1", "Brightside Consulting Ltd - Invoice 119 - 2026-03-03 - GBP",
         "Consulting, hours   7.5 x 85.00", "Total £{t}", [("Consulting, hours", "7.5", "85.00")])
qty_case("inv-F2", "Elektro Meier GmbH - Rechnung 2204 - 2026-02-17 - EUR",
         "Kabel NYM 3x1.5, Meter   12.75 x 3.20", "Gesamt EUR {t}", [("Kabel", "12.75", "3.20")])
qty_case("inv-F3", "Frutta Fresca S.r.l. - Fattura 91 - 2026-05-05 - EUR",
         "Pomodori, kg   2.35 x 14.00", "Totale {t}", [("Pomodori", "2.35", "14.00")])
qty_case("inv-F4", "Pixel Forge LLC - Invoice 5001 - 2026-07-07 - USD",
         "Design review (hrs)   0.25 x 120.00\nIcon set   3 x 40.00", "Due: ${t}",
         [("Design review", "0.25", "120.00"), ("Icon set", "3", "40.00")])
qty_case("inv-F5", "Studio Legale Bianchi - Fattura 33 - 2026-01-12 - EUR",
         "Consulenza telefonica, durata 1h 30min   tariffa 60.00 all'ora", "Totale {t}",
         [("Consulenza", "1.5", "60.00")], True, "time-as-quantity")
qty_case("inv-F6", "Quarry Direct Ltd - Invoice 880 - 2026-06-21 - GBP",
         "Crushed granite, tonnes   0.5 x 480.00", "Total £{t}", [("Crushed granite", "0.5", "480.00")])
qty_case("inv-F7", "AgriOil SA - Invoice 7012 - 2026-04-04 - EUR",
         "Olive oil, litres   125.5 x 1.80", "Total EUR {t}", [("Olive oil", "125.5", "1.80")])

# ---------- G: empty line descriptions ----------
L = [("", 2, "15.00"), ("Cleaning supplies", 1, "20.00")]
add("inv-G1", "G", f"""
Casa Limpia S.L. - Factura 2026-88 - 2026-02-02 - EUR
Cant.  Precio   Importe
2      15.00    30.00
Cleaning supplies   1   20.00   20.00
Total {tot(L)}
""", {"empty_descriptions": 1, "n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, True, "blank-row")
L = [("", 1, "250.00")]
add("inv-G2", "G", f"""
Invoice 12 from J. Okafor, carpenter, 2026-05-30, USD
Description: ____________________
Quantity: 1     Price: 250.00
TOTAL: {tot(L)}
""", {"empty_descriptions": 1, "n_lines": 1, "lines_total": str(tot(L)), "status": "ok"}, False, "blank-field")
L = [("Pallet jack", 1, "310.00"), ("", 4, "5.25")]
add("inv-G3", "G", f"""
Warehouse Pros Ltd | Inv 6603 | 2026-08-19 | GBP
Pallet jack      1     310.00
                 4       5.25
Total due £{tot(L)}
""", {"empty_descriptions": 1, "n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, False, "blank-row")
L = [("Photocopies", 100, "0.10"), ("", 1, "35.00")]
add("inv-G4", "G", f"""
Copyshop Zentrum - Rechnung 1005 - 2026-11-02 - EUR
Pos  Text         Menge  Preis
1    Photocopies   100    0.10
2                    1   35.00
Summe EUR {tot(L)}
""", {"empty_descriptions": 1, "n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, False, "blank-row")
L = [("", 3, "40.00")]
add("inv-G5", "G", f"""
Atelier Moreau — Facture 0412 — 2026-03-14 — EUR
Désignation : —
Qté 3   PU 40.00   Montant 120.00
Net à payer {tot(L)}
""", {"empty_descriptions": 1, "n_lines": 1, "lines_total": str(tot(L)), "status": "ok"}, False, "dash-description")
L = [("", 12, "7.50"), ("Setup fee", 1, "50.00")]
add("inv-G6", "G", f"""
Quick Print Co. Invoice QP-88, 2026-09-09, USD
Qty  Description        Unit    Total
12                      7.50    90.00
1    Setup fee         50.00    50.00
Amount due {tot(L)}
""", {"empty_descriptions": 1, "n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, False, "blank-row")
L = [("", 2, "99.00"), ("", 1, "45.00")]
add("inv-G7", "G", f"""
Handwerk Lenz — Rechnung 77 — 2026-12-01 — EUR
2 x 99.00 = 198.00
1 x 45.00 = 45.00
Gesamt {tot(L)}
""", {"empty_descriptions": 2, "n_lines": 2, "lines_total": str(tot(L)), "status": "ok"}, False, "blank-row")

# ---------- H: the supplier's name, as written ----------
def name_case(cid, name, head_tpl, core=False, tag="name"):
    L = [("Service", 1, "100.00")]
    add(cid, "H", f"{head_tpl.format(n=name)}\nService   1 x 100.00\nTotal 100.00 EUR", {"supplier": name}, core, tag)


name_case("inv-H1", "Müller & Söhne GmbH & Co. KG", "{n}\nHauptstr. 1, 70173 Stuttgart\nRechnung 551, 2026-01-15")
name_case("inv-H2", "ACME s.r.l.", "Invoice 12 / 2026-02-01\nFrom: {n}, Via Verdi 3, Parma")
name_case("inv-H3", "MÜLLER BAUSTOFFE GMBH", "{n}\nRechnung 77\n2026-03-03", True, "name-allcaps")
name_case("inv-H4", "O'Brien & Daughters Ltd.", "Invoice 440 dated 2026-04-04\n{n}\n1 Quay St, Cork")
name_case("inv-H5", "tiny-tools.io B.V.", "{n} - Prinsengracht 9, Amsterdam\nInvoice 2026-9 - 2026-05-05", False, "name-lowercase")
name_case("inv-H6", "Ñandú Servicios S.L.", "Factura 31 - 2026-06-06\nEmisor: {n}\nCalle Mayor 7, Madrid")
name_case("inv-H7", "ÅF Östberg Aktiebolag", "Faktura 1002 / 2026-07-07\n{n}\nStorgatan 2, Uppsala")

# ---------- added after the first break check: more cases on A, C, D (breaks left as they were) ----------
L = [("Hydraulic hose 1m", 6, "22.00"), ("Hose clamp", 12, "1.50")]
add("inv-A8", "A", f"""
Customer no. 20388 / Your PO: PO-7741
Invoice: SI-90214 of 2026-06-11
Seller: Flowtech Hydraulics Inc., 300 Industrial Way, Akron, OH
Buyer: Midwest Tractor Parts

Art. HH-100  Hydraulic hose 1m   6 x 22.00
Art. HC-020  Hose clamp         12 x 1.50
Total USD {tot(L)}
""", {"supplier": "Flowtech Hydraulics Inc.", "invoice_number": "SI-90214", "descriptions": ["hydraulic hose", "hose clamp"], "n_lines": 2, "status": "ok"}, False, "decoy-ids")
L = [("Pannelli isolanti", 15, "31.00")]
add("inv-A9", "A", f"""
Spett.le Edilcasa Srl (cliente)
Ordine n. 3391 del 02/03/2026
FATTURA N. 214/E del 05/03/2026
Fornitore: Isolmax S.p.A., Via dell'Industria 5, Verona
Cod. art. PI-60   Pannelli isolanti   15 x 31.00
Totale EUR {tot(L)}
""", {"supplier": "Isolmax S.p.A.", "invoice_number": "214/E", "descriptions": ["pannelli isolanti"], "n_lines": 1, "status": "ok"}, False, "decoy-ids")
L = [("Annual licence", 1, "1200.00"), ("Onboarding workshop", 2, "300.00")]
add("inv-A10", "A", f"""
Reference (your account): ACC-55120
Invoice number INV-0071-26   Issue date 2026-02-12
Bill to: Calder & Finch LLP
Issued by: Datalume Software Ltd, Cambridge
SKU LIC-A  Annual licence   1 x 1200.00
SKU WS-2   Onboarding workshop  2 x 300.00
Total GBP {tot(L)}
""", {"supplier": "Datalume Software Ltd", "invoice_number": "INV-0071-26", "descriptions": ["annual licence", "onboarding workshop"], "n_lines": 2, "status": "ok"}, False, "decoy-ids")
L = [("Reparatur Heizung", 3, "58.00")]
add("inv-A11", "A", f"""
Rechnung RE-2026-335 · Kundennummer 99120 · Auftrag A-4471
Datum: 14.08.2026
Wärmetechnik Hoffmann e.K., Lindenallee 8, Kassel
Leistungsempfänger: Hausverwaltung Roth
Pos. 1: Reparatur Heizung (Art. HZ-1)   3 Std. x 58.00
Gesamtbetrag EUR {tot(L)}
""", {"supplier": "Wärmetechnik Hoffmann e.K.", "invoice_number": "RE-2026-335", "descriptions": ["reparatur heizung"], "n_lines": 1, "status": "ok"}, False, "decoy-ids")

cur_case("inv-C9", "Cape Town Crafts (Pty) Ltd, 14 Long St, Cape Town, South Africa\nInvoice CT-2210  Date: 2026-03-19 VAT reg 4120",
         "Beaded necklace   10 x R 85.00\nTotal R 850.00", "ZAR", False, "currency-unstated")
cur_case("inv-C10", "Oslo Fjord Sjømat AS, Bryggegata 3, 0250 Oslo, Norge\nFaktura 4412  Fakturadato 2026-04-08",
         "Laks, kg   20 x 180.00\nMVA 15%: inkludert\nTotal 3600.00 kr", "NOK", False, "currency-unstated")
cur_case("inv-C11", "Pacific Surf Gear Ltd, 20 Queen St, Auckland, New Zealand\nInvoice 2210  Date: 2026-05-22",
         "Wetsuit   4 x NZ$ 210.00\nTotal NZ$ 840.00", "NZD", False, "currency")
cur_case("inv-C12", "Warszawa Meble Sp. z o.o., ul. Marszałkowska 10, Warszawa\nFaktura 112/2026  Data: 2026-06-30",
         "Krzesło   8 x 150.00 zł\nRazem do zapłaty: 1200.00 zł", "PLN", False, "currency-unstated")
cur_case("inv-C13", "Tata Spice Traders Pvt Ltd, MG Road, Bengaluru, India\nInvoice TS/26/045  Date: 2026-07-12",
         "Cardamom, kg   5 x ₹ 2,400.00\nTotal ₹ 12,000.00", "INR", False, "currency")

L = [("Sandstone tile", 80, "9.50"), ("Adhesive 25kg", 6, "18.00"), ("Freight", 1, "65.00")]
add("inv-D8", "D", f"""
Terra Stone Ltd - Invoice 3301 - 2026-05-12 - GBP
Sandstone tile   80 x 9.50
Adhesive 25kg     6 x 18.00
Freight           1 x 65.00
Total due {tot(L)}
""", {"n_lines": 3, "lines_total": str(tot(L)), "status": "ok"}, False, "freight")
L = [("Training day", 2, "700.00"), ("Travel expenses", 1, "86.40"), ("Admin fee", 1, "25.00")]
add("inv-D9", "D", f"""
Invoice 2026-0230 from Coachworks GmbH, 2026-10-10, EUR
Training day      2 x 700.00
Travel expenses   1 x 86.40
Admin fee         1 x 25.00
Total {tot(L)}
""", {"n_lines": 3, "lines_total": str(tot(L)), "status": "ok"}, False, "fees")
L = [("Standing desk", 5, "420.00"), ("Cable tray", 5, "35.00"), ("Assembly service", 1, "150.00")]
add("inv-D10", "D", f"""
Invoice no. 8812 - Officefit Inc. - 2026-03-27 - USD
Standing desk      5 x 420.00
Cable tray         5 x 35.00
Assembly service   1 x 150.00
Balance due: {tot(L)}
""", {"n_lines": 3, "lines_total": str(tot(L)), "status": "ok"}, False, "service-line")
L = [("Paperback books", 40, "7.00"), ("Shipping and handling", 1, "18.00"), ("Promotional discount", 1, "-28.00")]
add("inv-D11", "D", f"""
Bookworm Wholesale Ltd, Invoice BW-118, 2026-09-02, GBP
Paperback books         40 x 7.00
Shipping and handling    1 x 18.00
Promotional discount     1 x -28.00
Amount due: {tot(L)}
""", {"n_lines": 3, "lines_total": str(tot(L)), "status": "ok"}, False, "discount-and-fee")
L = [("Mietwagen Tagesmiete", 4, "55.00"), ("Kraftstoffzuschlag", 1, "22.40"), ("Zustellung", 1, "30.00")]
add("inv-D12", "D", f"""
AutoVermietung Süd GmbH - Rechnung 66012 - 12.11.2026 - EUR
Mietwagen Tagesmiete   4 x 55.00
Kraftstoffzuschlag     1 x 22.40
Zustellung             1 x 30.00
Rechnungsbetrag EUR {tot(L)}
""", {"n_lines": 3, "lines_total": str(tot(L)), "status": "ok"}, False, "surcharges")

out = Path(__file__).with_name("cases.jsonl")
out.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in cases) + "\n", encoding="utf-8")
print(len(cases), "cases")
