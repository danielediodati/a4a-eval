"""Writes cases.jsonl: python evals/extract_invoice/gen_cases.py evals/extract_invoice/cases.jsonl
cases.jsonl is the eval set; this file only keeps its texts readable."""
import json, sys

L1 = "Which text is the supplier, the invoice number, each line's description"
L2 = "What an ambiguous date means (02/10/2026)"
L3 = "Which currency the invoice is in"
L4 = "Which entries are lines (delivery, discounts)"
L5 = "Negative amounts, for discounts and credit notes"
L6 = "Non-integer quantities (hours, metres, kilos)"
L7 = "An empty line description"
L8 = "The supplier's name, as written"

cases = []


def add(id, line, text, expected, tags, core=False):
    cases.append({"id": id, "core": core, "input": {"text": text.strip("\n")}, "expected": expected,
                  "covers": [line], "source": "built from the charter", "tags": tags})


# ---- L1: supplier / number / description
add("inv-sup-01", L1, """
INVOICE
Bill to:
Meridian Books Ltd
14 Quay Road, Dublin 2, Ireland

Nordlicht Verpackungen GmbH
Hafenstrasse 12, 20457 Hamburg, Germany
USt-IdNr. DE123456789

Invoice no.: NV-2026-0457
Date: 14.09.2026

Pos | Description               | Qty | Unit price | Amount
1   | Cartons 40x30, pack of 50 | 6   | 12.50      | 75.00

Total due: EUR 75.00
Payable within 14 days to IBAN DE02 1203 0000 0000 2020 51
""", {"supplier": "Nordlicht Verpackungen GmbH"}, ["supplier"])

add("inv-sup-02", L1, """
Subject: Invoice for October work

Hi Aoife,

Please find below the invoice for the boiler service at your office on 3 October.

Boiler service (annual)   1 x 180.00
Replacement valve         2 x 22.50
Total: 225.00 GBP

Payment by bank transfer please, details on request.

Kind regards,
Declan Okafor
Okafor & Daughters Plumbing and Heating
Invoice ref OD-2026-31
Date: 5 October 2026
""", {"supplier": "Okafor & Daughters Plumbing and Heating"}, ["supplier"], core=True)

add("inv-sup-03", L1, """
TAX INVOICE
Customer: HARTLEY & WEBB SOLICITORS LLP
          22 King Street, Manchester M2 4LQ
Invoice number: 7781   Invoice date: 12 November 2026
Customer account: HW-009

Description                         Qty   Price    Total
Toner cartridge black               2     64.00    128.00
A4 copier paper (box of 5 reams)    3     21.00    63.00

Total GBP 191.00

Supplied by Pennine Office Supplies Ltd, Registered in England No. 04419872
""", {"supplier": "Pennine Office Supplies Ltd"}, ["supplier"])

add("inv-num-01", L1, """
Corsair Fasteners Inc.
Order no. 88213    Customer no. 4471
Invoice no. INV-7730     Invoice date: 2026-08-19
Item          Qty   Price   Amount
Hex bolts M8  300   0.12    36.00
Total USD 36.00
""", {"invoice_number": "INV-7730"}, ["number"])

add("inv-num-02", L1, """
Kuhn Metallbau GmbH, Stuttgart
Rechnung
Kundennummer: 20-4471
Bestellnummer: B-99120
Rechnungsnummer: 2026/0198
Rechnungsdatum: 03.03.2026
Pos. Beschreibung   Menge  Einzelpreis  Betrag
1    Stahltraeger 3m   4     85,00       340,00
Gesamtbetrag EUR 340,00
""", {"invoice_number": "2026/0198"}, ["number"], core=True)

add("inv-num-03", L1, """
Atelier Lemoine SARL - Lyon
Ref. commande : PO-5521
FACTURE n° F-2026-118 du 9 juin 2026
Designation | Qte | PU | Montant
Bois de chene, planche | 10 | 18,00 | 180,00
Total a payer : 180,00 EUR
""", {"invoice_number": "F-2026-118"}, ["number"])

add("inv-num-04", L1, """
Harbour Lights Catering
INVOICE
No
00042781
PO reference: 5500123456
Date: 21 January 2026
2 x Buffet lunch @ 95.00     190.00
TOTAL £190.00
""", {"invoice_number": "00042781"}, ["number"])

add("inv-desc-01", L1, """
Delmar Industrial Supply, Houston TX
Invoice 55102 - November 4, 2026
SKU     Description                       Qty  Unit    Ext
4410    Hex bolts M8 x 40 (box of 100)    3    9.90    29.70
7782    Flat washers M8 (box of 200)      2    4.25    8.50
Total USD 38.20
""", {"descriptions_contain": ["hex bolts", "flat washers"]}, ["description"])

add("inv-desc-02", L1, """
Brightwell Paper Ltd - Invoice BP-2291 - 2 Oct 2026
Description                 Qty   Price    Amount
Recycled A4 paper, 80gsm,
  white, box of 5 reams     12    24.50    294.00
Delivery                    1     15.00    15.00
Total EUR 309.00
""", {"descriptions_contain": ["recycled a4 paper, 80gsm", "box of 5 reams", "delivery"]}, ["description"])

add("inv-desc-03", L1, """
Officina Rossi S.n.c. - Milano
Fattura n. 2026-044 del 18/05/2026
Descrizione                              Q.ta  Prezzo   Importo
Manutenzione trimestrale impianto         1    450,00   450,00
Sostituzione filtro aria                  2     35,00    70,00
Totale da pagare: € 520,00
""", {"descriptions_contain": ["manutenzione trimestrale impianto", "sostituzione filtro aria"]},
    ["description"])

# ---- L2: ambiguous dates
add("date-01", L2, """
Thames Valley Stationers Ltd
Unit 4, Reading Business Park, Reading RG2 6AB, United Kingdom
VAT Reg No GB 123 4567 89
INVOICE 20413
Invoice date: 02/10/2026
Payment terms: 30 days
Item                Qty  Price   Amount
Ring binders A4      10  2.40    24.00
Invoice total: £24.00
""", {"issue_date": "2026-10-02"}, ["dmy"])

add("date-02", L2, """
Papeleria Castilla S.L.
Calle de Alcala 120, 28009 Madrid, Espana
NIF B-83123456
Factura nº 2026-0873
Fecha: 02/10/2026
Concepto            Cantidad  Precio   Importe
Cuadernos A5           20     1,90     38,00
Total a pagar: 38,00 €
""", {"issue_date": "2026-10-02"}, ["dmy"])

add("date-03", L2, """
Lone Star Janitorial Supply, LLC
2100 Commerce St, Dallas, TX 75201
INVOICE #3318
Date: 02/10/2026
Terms: Net 30
Item                  Qty   Price    Amount
Trash bags, case        8   18.50    148.00
Total due: $148.00
""", {"issue_date": "2026-02-10"}, ["mdy"], core=True)

add("date-04", L2, """
Maison Duval SAS
18 rue de Rivoli, 75004 Paris, France
Facture N° 2026-5521
Date de facture : 03/11/2026
Designation       Qte  PU HT   Montant HT
Chandelles          6  7,50    45,00
Total : 45,00 EUR
""", {"issue_date": "2026-11-03"}, ["dmy"])

add("date-05", L2, """
Cascade Print Works Inc.
901 Pine Street, Seattle, WA 98101
Invoice 90017
Invoice date: 10/02/2026     Due date: 11/01/2026
Item                  Qty  Rate    Amount
Business cards (500)    4  32.00   128.00
Total: $128.00
""", {"issue_date": "2026-10-02"}, ["mdy"])

add("date-06", L2, """
Southern Cross Landscaping Pty Ltd
55 George Street, Sydney NSW 2000, Australia
ABN 12 345 678 901
TAX INVOICE 1187
Date: 04/08/2026
Mulch, bulk (cubic metres)   6   45.00   270.00
Total AUD 270.00
""", {"issue_date": "2026-08-04"}, ["dmy"])

add("date-07", L2, """
Cartoleria Moretti S.r.l.
Via del Corso 88, 00186 Roma
Fattura n. 311
Data: 07/08/2026
Descrizione          Q.ta  Prezzo  Importo
Risme carta A4         10   4,20    42,00
Totale € 42,00
""", {"issue_date": "2026-08-07"}, ["dmy"])

add("date-08", L2, """
Blue Ridge Welding Supply, Inc.
410 Main Street, Asheville, NC 28801
Invoice 4471
Invoice Date: 03/04/2026   Terms: Net 15
Item                  Qty   Price    Amount
Welding rod, 5 lb       6   12.00    72.00
Total due $72.00
""", {"issue_date": "2026-03-04"}, ["mdy"])

add("date-09", L2, """
Golden State Tile & Stone
1200 Harbor Drive, San Diego, CA 92101
INV-1180
Date: 06/07/2026
Floor tile, box of 10     10   31.00   310.00
Total: USD 310.00
""", {"issue_date": "2026-06-07"}, ["mdy"])

add("date-10", L2, """
Great Lakes Marine Parts LLC
Cleveland, Ohio
Invoice 227        Date: 09/08/2026
Bilge pump          2 @ 85.00    170.00
Amount due $170.00
""", {"issue_date": "2026-09-08"}, ["mdy"])

# ---- L3: currency
add("cur-01", L3, """
Ferramenta Bianchi S.r.l., Via Roma 5, Bologna
Fattura 912 del 15 settembre 2026
Viti inox       200   0,15    30,00
Totale € 30,00
""", {"currency": "EUR"}, ["symbol"])

add("cur-02", L3, """
Camden Bike Repairs, 12 Chalk Farm Road, London NW1
Invoice 55 - 4 June 2026
Puncture repair   3 x £12.00   £36.00
Total due £36.00
""", {"currency": "GBP"}, ["symbol"])

add("cur-03", L3, """
Nordic Kaffe AB, Drottninggatan 10, 111 51 Stockholm
Faktura 2026-77, 3 mars 2026
Kaffebonor 5 kg x 250 kr = 1 250 kr
Att betala: 1 250 kr
""", {"currency": "SEK"}, ["symbol"])

add("cur-04", L3, """
Papeleria La Estrella S.A. de C.V.
Av. Insurgentes Sur 1602, Ciudad de Mexico, CDMX
RFC PES9801011A1
Factura A-2210
Fecha: 14 de agosto de 2026
Cuadernos profesionales   10 x $45.00 = $450.00
Total $450.00
""", {"currency": "MXN"}, ["symbol"])

add("cur-05", L3, """
Fjord Rorlegger AS, Storgata 22, 0184 Oslo
Org.nr 987 654 321 MVA
Fakturanummer 2026-31
Fakturadato: 12.06.2026
Utskifting av kran         1      1 250,00
A betale: 1 250,00
""", {"currency": "NOK"}, ["unstated"], core=True)

add("cur-06", L3, """
Klein Maschinenbau GmbH, Dresden, Germany
Invoice 2026-410, 1 July 2026
Spare part, spindle motor   1 x 900.00
Total: USD 900.00 (invoiced in US dollars)
""", {"currency": "USD"}, ["stated"])

add("cur-07", L3, """
Sakura Tea Co., Ltd., Kyoto, Japan
Invoice 2026-088, 2026-04-17
Sencha 100g   5 x ¥2,400   ¥12,000
Total ¥12,000
""", {"currency": "JPY"}, ["symbol"])

add("cur-08", L3, """
Cotswold Honey Farm
Stow-on-the-Wold, Gloucestershire GL54 1AA
Invoice 17, 3 March 2026
Wildflower honey 340g   12 x 6.50   78.00
Total due 78.00
""", {"currency": "GBP"}, ["unstated"])

# ---- L4: which entries are lines
add("lines-01", L4, """
Brightwell Paper Ltd - Invoice BP-2291 - 2 Oct 2026
A4 paper, box of 5 reams   12 x 24.50   294.00
Delivery                    1 x 15.00    15.00
Amount due EUR 309.00
""", {"line_amounts": ["294.00", "15.00"]}, ["delivery"])

add("lines-02", L4, """
Granite & Oak Joinery - Invoice 2209 - 7 July 2026
Oak shelf board 1.2m    3 @ 48.00    144.00
Brackets (pair)         6 @ 5.50      33.00
Subtotal                             177.00
Shipping & handling                   19.00
Total due GBP 196.00
""", {"line_amounts": ["144.00", "33.00", "19.00"]}, ["subtotal"])

add("lines-03", L4, """
Pinecone Design Studio - Invoice 0731 - 31 July 2026
Logo design                1 @ 900.00   900.00
Business card layout       1 @ 250.00   250.00
Returning client discount             -115.00
Total due USD 1,035.00
""", {"line_amounts": ["900.00", "250.00", "-115.00"]}, ["discount"])

add("lines-04", L4, """
Alpine Wine Merchants - Invoice AW-5521 - 10 Dec 2026
Riesling 2023 (case of 6)    4 @ 72.00   288.00
Gift packaging                           12.00
Transport insurance                       9.00
Total due EUR 309.00
""", {"line_amounts": ["288.00", "12.00", "9.00"]}, ["fees"])

add("lines-05", L4, """
Hollis Electrical Contractors - Invoice 3040 - 1 March 2026
MATERIALS
Cable 2.5mm (50m drum)     2 @ 85.00   170.00
Sockets, double            8 @ 6.25     50.00
LABOUR
Electrician, hours         6 @ 55.00   330.00
Materials subtotal: 220.00   Labour subtotal: 330.00
Total due GBP 550.00
""", {"line_amounts": ["170.00", "50.00", "330.00"]}, ["sections"])

add("lines-06", L4, """
Kestrel Courier Services - Invoice 77120 - 30 September 2026
Page 1 of 2
Parcel delivery, zone A   40 @ 6.50   260.00
Parcel delivery, zone B   25 @ 9.00   225.00
Carried forward                       485.00
Page 2 of 2
Brought forward                       485.00
Parcel delivery, zone C   10 @ 14.00  140.00
Fuel surcharge                         31.25
Total due GBP 656.25
""", {"line_amounts": ["260.00", "225.00", "140.00", "31.25"]}, ["carried-forward"], core=True)

# ---- L5: negative amounts
add("neg-01", L5, """
CREDIT NOTE CN-0031
Lumen Lighting Ltd - 9 March 2026
Re: invoice LL-2290 - goods returned
Desk lamp, returned     4 @ 35.00      (140.00)
Total credit: (140.00) GBP
""", {"line_amounts": ["-140.00"]}, ["credit-note"])

add("neg-02", L5, """
Credit note 4410 - Rhine Valley Wines GmbH - 2 February 2026
Corked bottles credited      -6 x 11.50      -69.00
Restocking fee                1 x 5.00         5.00
Net credit EUR -64.00
""", {"line_amounts": ["-69.00", "5.00"]}, ["credit-note"], core=True)

add("neg-03", L5, """
Tern Bicycles Ltd - Invoice T-1204 - 14 April 2026
Tyres 700c             4 @ 38.00   152.00
Inner tubes            6 @ 4.50     27.00
Loyalty discount                   -17.90
Total due GBP 161.10
""", {"line_amounts": ["152.00", "27.00", "-17.90"]}, ["discount"])

add("neg-04", L5, """
Rechnung 90044512 - Hartmann Bueromoebel GmbH - 11.05.2026
Buerostuhl Modell X     2     189,00     378,00
Gutschrift Altgeraet    1      40,00      40,00-
Zahlbetrag EUR 338,00
""", {"line_amounts": ["378.00", "-40.00"]}, ["trailing-minus"])

add("neg-05", L5, """
Fenwick Print & Copy - Invoice 6120 - 8 May 2026
Flyers A5 (1000)            3 @ 60.00   180.00
10% trade discount                      -18.00
Total due GBP 162.00
""", {"line_amounts": ["180.00", "-18.00"]}, ["discount"])

add("neg-06", L5, """
Credit note CN-77 - Orchard Fresh Produce - 20 June 2026
Apples, rejected on delivery   25 kg @ 2.40    -60.00
Total credit EUR -60.00
""", {"line_amounts": ["-60.00"]}, ["credit-note"])

# ---- L6: non-integer quantities
add("qty-01", L6, """
Lindqvist Consulting - Invoice 2026-14 - 30 June 2026
Strategy workshop        7.5 h @ 85.00     637.50
Travel time              2 h @ 42.50        85.00
Total due EUR 722.50
""", {"quantities": ["7.5", "2"]}, ["hours"])

add("qty-02", L6, """
Harrow & Bell Fabrics - Invoice 8812 - 12 February 2026
Linen, natural          12.75 m @ 8.40    107.10
Cotton lining            3.5 m @ 4.00      14.00
Total GBP 121.10
""", {"quantities": ["12.75", "3.5"]}, ["metres"])

add("qty-03", L6, """
Casa del Gusto - Fattura 408 - 6 ottobre 2026
Parmigiano Reggiano    2.350 kg @ 18.00    42.30
Prosciutto crudo       1.2 kg @ 32.00      38.40
Totale EUR 80.70
""", {"quantities": ["2.35", "1.2"]}, ["kilos"])

add("qty-04", L6, """
Delmar Architects - Invoice 2026-09 - September 15, 2026
Site survey        0.5 day @ 600.00      300.00
Drawings           3.25 days @ 600.00   1950.00
Total USD 2,250.00
""", {"quantities": ["0.5", "3.25"]}, ["days"])

add("qty-05", L6, """
Berger Unternehmensberatung - Rechnung 77 - 28.02.2026
Beratung            3,5 Std.   62,00    217,00
Reisekosten         1 Pauschale 48,00    48,00
Gesamt EUR 265,00
""", {"quantities": ["3.5", "1"]}, ["comma-decimal"], core=True)

add("qty-06", L6, """
Lingua Servizi AG, Zurich - Invoice 2026-6 - 11 November 2026
Translation, DE-EN         1.25 h @ 120.00   150.00
Proofreading               0.75 h @ 120.00    90.00
Total CHF 240.00
""", {"quantities": ["1.25", "0.75"]}, ["hours"])

add("qty-07", L6, """
Stonebridge Aggregates - Invoice 4410 - 2 April 2026
Gravel 20mm       4.8 t @ 27.50     132.00
Sharp sand        2.5 t @ 22.00      55.00
Total due GBP 187.00
""", {"quantities": ["4.8", "2.5"]}, ["tonnes"])

# ---- L7: empty description
add("empty-01", L7, """
Invoice 118 / J. Moreau, plumber, Lyon / 3 March 2026
Qty   Price    Amount
2     45.00    90.00
1     120.00   120.00
Total due EUR 210.00
""", {"empty_descriptions": "all"}, ["all-empty"])

add("empty-02", L7, """
Boiler Rescue Ltd - Invoice 31 - 6 January 2026
Description              Qty   Price    Amount
Boiler service            1    120.00   120.00
                          2     15.00    30.00
Total due GBP 150.00
""", {"empty_descriptions": [1]}, ["one-empty"])

add("empty-03", L7, """
Frisch & Fein GmbH - Rechnung 2026-77 - 12.03.2026
| Beschreibung | Menge | Preis | Betrag |
|              | 5     | 8,00  | 40,00  |
|              | 2     | 10,00 | 20,00  |
Summe EUR 60,00
""", {"empty_descriptions": "all"}, ["all-empty"])

add("empty-04", L7, """
Taller Hermanos Ruiz - Factura 118 - 3 de abril de 2026
Cant.   Precio   Importe
3       14,00    42,00
1       60,00    60,00
Total: 102,00 EUR
""", {"empty_descriptions": "all"}, ["all-empty"])

add("empty-05", L7, """
Bakkerij de Gouden Korst - Factuur 5021 - 9 september 2026
Aantal   Prijs   Bedrag
24       1,20    28,80
12       2,50    30,00
Totaal EUR 58,80
""", {"empty_descriptions": "all"}, ["all-empty"], core=True)

add("empty-06", L7, """
Ridgeway Hire - Invoice 5532 - 17 August 2026
Item          Qty   Price    Amount
              4     25.00    100.00
Setup fee     1     30.00     30.00
Total due GBP 130.00
""", {"empty_descriptions": [0]}, ["one-empty"])

add("empty-07", L7, """
Invoice 902 - Dale Printing - 22 May 2026
Qty   Rate   Total
10    3.00   30.00
Total USD 30.00
""", {"empty_descriptions": "all"}, ["all-empty"])

# ---- L8: supplier name as written
add("name-01", L8, """
Müller & Söhne Elektrotechnik GmbH & Co. KG
Bahnhofstr. 3, 80335 München
Rechnung 2026-1045 vom 21.04.2026
Kabeltrommel   1 Stk   45,00   45,00
Gesamt EUR 45,00
""", {"supplier_exact": "Müller & Söhne Elektrotechnik GmbH & Co. KG"}, ["diacritics"])

add("name-02", L8, """
O'Brien-Walsh Haulage (Cork) Ltd.
Invoice 3321 - 14 March 2026
Haulage, Cork to Dublin   1 x 340.00
Total EUR 340.00
""", {"supplier_exact": "O'Brien-Walsh Haulage (Cork) Ltd."}, ["punctuation"])

add("name-03", L8, """
ACME TOOLING S.R.L.
Via dell'Industria 7, Brescia
Fattura 2026/88 del 02/12/2026
Frese in metallo duro   4 x 55,00   220,00
Totale € 220,00
""", {"supplier_exact": "ACME TOOLING S.R.L."}, ["caps"])

add("name-04", L8, """
pixel&co studio
invoice 12 - 3 May 2026
Web design, landing page   1 x 800.00
Total EUR 800.00
""", {"supplier_exact": "pixel&co studio"}, ["lowercase"], core=True)

add("name-05", L8, """
Brasserie Le Cochon d'Or SARL
12 place du Marche, 69001 Lyon
Facture 2026-204 du 7 juillet 2026
Menu groupe   20 x 28,00   560,00
Total 560,00 EUR
""", {"supplier_exact": "Brasserie Le Cochon d'Or SARL"}, ["apostrophe"])

add("name-06", L8, """
J.&K. Tanaka Co., Ltd.
Osaka, Japan
Invoice 7731 - 2026-09-30
Packaging film   30 x ¥1,500   ¥45,000
Total ¥45,000
""", {"supplier_exact": "J.&K. Tanaka Co., Ltd."}, ["punctuation"])

add("name-07", L8, """
Šuštar d.o.o.
Ljubljanska cesta 14, 1000 Ljubljana
Račun št. 2026-118, 5. 11. 2026
Delo   4 ur x 30,00   120,00
Skupaj 120,00 EUR
""", {"supplier_exact": "Šuštar d.o.o."}, ["diacritics"])

# ---- added after the first break check: lines short of cases or missed by a break
add("lines-07", L4, """
Fernhill Garden Centre - Invoice FG-310 - 12 April 2026
Lavender plants (3L)      10 @ 8.50      85.00
Terracotta pots            4 @ 12.00     48.00
Delivery charge                          10.00
Total due GBP 143.00
""", {"line_amounts": ["85.00", "48.00", "10.00"]}, ["delivery"])

add("lines-08", L4, """
Volker Elektro GmbH - Rechnung 5512 - 03.06.2026
Netzteil 24V          3    28,00     84,00
Kabel 5m              4     6,50     26,00
Zwischensumme                       110,00
Mengenrabatt                        -11,00
Versand                               7,90
Gesamt EUR 106,90
""", {"line_amounts": ["84.00", "26.00", "-11.00", "7.90"]}, ["discount", "subtotal"])

add("lines-09", L4, """
Orion Web Hosting - Invoice 20933 - 1 May 2026
Shared hosting, 12 months     1 @ 120.00   120.00
Domain registration           2 @ 15.00     30.00
Total                                      150.00
Payable by direct debit on 8 May.
Total due USD 150.00
""", {"line_amounts": ["120.00", "30.00"]}, ["total-row"])

add("lines-10", L4, """
Bookshop Willow - Invoice 1180 - 3 December 2026
The Rings of Time (hardback)   2 @ 18.99   37.98
Bookmark set                   1 @ 4.50     4.50
Postage and packing                         3.95
Gift voucher applied                      -10.00
Total due GBP 36.43
""", {"line_amounts": ["37.98", "4.50", "3.95", "-10.00"]}, ["delivery", "discount"])

add("lines-11", L4, """
Distribuciones Norte S.L. - Factura 7781 - 15 de marzo de 2026
Aceite de oliva 5L     6    32,00    192,00
Vinagre de Jerez       3     6,50     19,50
Gastos de envio                       14,00
Total factura: 225,50 EUR
""", {"line_amounts": ["192.00", "19.50", "14.00"]}, ["delivery"])

add("lines-12", L4, """
Aldous & Pryce Consulting - Invoice 0452 - 28 February 2026
Advisory services, February    1 @ 3,000.00   3,000.00
Expenses: train fares                           86.40
Expenses: hotel                                210.00
Early payment discount 2%                      -60.00
Amount due GBP 3,236.40
""", {"line_amounts": ["3000.00", "86.40", "210.00", "-60.00"]}, ["fees", "discount"])

add("neg-07", L5, """
CREDIT NOTE 5509 - Blackthorn Stationery Ltd - 17 September 2026
Notebooks A5 (returned)   -20 @ 2.50    -50.00
Pens, blue (returned)     -50 @ 0.60    -30.00
Total credit GBP -80.00
""", {"line_amounts": ["-50.00", "-30.00"]}, ["credit-note"])

add("neg-08", L5, """
Mercato Ortofrutticolo S.p.A. - Fattura 66 - 21/03/2026
Arance        40 kg @ 1,80    72,00
Limoni        25 kg @ 2,40    60,00
Sconto fedelta               -13,20
Totale EUR 118,80
""", {"line_amounts": ["72.00", "60.00", "-13.20"]}, ["discount"])

add("neg-09", L5, """
AVOIR n° AV-2026-09 - Atelier Lemoine SARL - 4 juillet 2026
Planches de chene retournees   5 x 18,00    -90,00
Total avoir : -90,00 EUR
""", {"line_amounts": ["-90.00"]}, ["credit-note"])

add("neg-10", L5, """
Seaview Marine Supplies - Invoice 3318 - 9 August 2026
Anchor, 10kg galvanised         1 @ 145.00    145.00
Rope 12mm (per metre)          30 @ 1.20       36.00
Credit: returned shackles       4 @ -6.50     -26.00
Total due USD 155.00
""", {"line_amounts": ["145.00", "36.00", "-26.00"]}, ["credit-line"])

add("neg-11", L5, """
Lakeside Event Hire - Invoice 604 - 30 October 2026
Marquee hire, weekend      1 @ 850.00    850.00
Chair hire (80)           80 @ 1.50      120.00
Credit, chairs not used (20)              30.00 CR
Total due GBP 940.00
""", {"line_amounts": ["850.00", "120.00", "-30.00"]}, ["cr-suffix"])

add("cur-09", L3, """
Nordby Isenkram ApS, Vesterbrogade 40, 1620 Kobenhavn V
CVR 12345678
Faktura 2026-318, 9. april 2026
Boremaskine     2 stk.   450,00 kr.    900,00 kr.
I alt at betale 900,00 kr. (inkl. moms)
""", {"currency": "DKK"}, ["symbol"])

add("cur-10", L3, """
Pekarna U Mostu s.r.o., Mostecka 12, 118 00 Praha 1
ICO 12345678
Faktura c. 2026-051, datum vystaveni 14. 5. 2026
Chleb 40 ks x 45 Kc = 1 800 Kc
Celkem k uhrade: 1 800 Kc
""", {"currency": "CZK"}, ["symbol"])

add("cur-11", L3, """
Wattle Electrical Pty Ltd
12 Collins Street, Melbourne VIC 3000
ABN 98 765 432 109
Tax Invoice 5521    Date: 21 July 2026
Switchboard upgrade   1   1,450.00   1,450.00
GST included in total
Total 1,450.00
""", {"currency": "AUD"}, ["unstated"])

add("cur-12", L3, """
Maple Leaf Roofing Ltd.
88 Queen Street West, Toronto, ON M5H 2N2
HST# 123456789 RT0001
Invoice 4410, March 12, 2026
Shingle repair   1 @ $2,400.00   $2,400.00
Total due $2,400.00
""", {"currency": "CAD"}, ["symbol"])

add("cur-13", L3, """
Piekarnia Kowalski Sp. z o.o., ul. Marszalkowska 15, 00-624 Warszawa
NIP 521-000-00-00
Faktura nr FV/2026/087 z dnia 8.07.2026
Chleb zytni   30 szt.   6,50 zl   195,00 zl
Do zaplaty: 195,00 zl
""", {"currency": "PLN"}, ["symbol"])

add("qty-08", L6, """
Hartwell Fuels - Invoice 9031 - 5 May 2026
Diesel            245.5 l @ 1.62    397.71
AdBlue             20 l @ 1.10       22.00
Total GBP 419.71
""", {"quantities": ["245.5", "20"]}, ["litres"])

add("qty-09", L6, """
Bluegum Timber - Invoice 777 - 8 October 2026
Pine decking       18.6 m2 @ 42.00    781.20
Fixings            2.5 kg @ 9.00       22.50
Total AUD 803.70
""", {"quantities": ["18.6", "2.5"]}, ["metres"])

add("qty-10", L6, """
Studio Pallas - Invoice 54 - 19 January 2026
Photography         6.5 hours @ 140.00    910.00
Retouching          3.25 hours @ 80.00    260.00
Total EUR 1,170.00
""", {"quantities": ["6.5", "3.25"]}, ["hours"])

add("qty-11", L6, """
Alpenhof Kaeserei - Rechnung 3312 - 14.08.2026
Bergkaese    3,75 kg x 24,00    90,00
Butter       1,5 kg x 12,00     18,00
Gesamt EUR 108,00
""", {"quantities": ["3.75", "1.5"]}, ["kilos", "comma-decimal"])

add("qty-12", L6, """
Coastal Skip Hire - Invoice 8120 - 11 June 2026
Soil disposal      3.4 tonnes @ 55.00    187.00
Skip hire          1 week @ 120.00       120.00
Total GBP 307.00
""", {"quantities": ["3.4", "1"]}, ["tonnes"])

add("empty-08", L7, """
Invoice 77 - R. Alvarez - 14 February 2026
Qty   Unit price   Amount
3     20.00        60.00
2     35.00        70.00
5     8.00         40.00
Total due USD 170.00
""", {"empty_descriptions": "all"}, ["all-empty"])

add("empty-09", L7, """
Tischlerei Hoffmann - Rechnung 2026-19 - 05.05.2026
Bezeichnung            Menge  Preis   Betrag
Eichenbrett            4      22,00   88,00
                       6      3,50    21,00
Montage                1      40,00   40,00
Gesamt EUR 149,00
""", {"empty_descriptions": [1]}, ["one-empty"])

add("empty-10", L7, """
Fattura 233 - Lavanderia Aurora - 18 ottobre 2026
Q.ta   Prezzo   Importo
5      9,00     45,00
2      12,50    25,00
Totale EUR 70,00
""", {"empty_descriptions": "all"}, ["all-empty"])

# ---- added after the second break check: dates (break-03) and currency (break-05) missed
add("date-11", L2, """
Pennine Tea Merchants Ltd
7 Market Place, Leeds LS1 5AB
Invoice 1022
Invoice date: 04/09/2026
Darjeeling loose leaf (1kg)   5   18.00   90.00
Total due £90.00
""", {"issue_date": "2026-09-04"}, ["dmy"])

add("date-12", L2, """
Liffey Bookbinders Ltd
3 Capel Street, Dublin 1, Ireland
VAT IE1234567T
Invoice No. 2026-0612
Date: 06/11/2026
Book rebinding   4 @ 35.00   140.00
Total due EUR 140.00
""", {"issue_date": "2026-11-06"}, ["dmy"])

add("date-13", L2, """
Livraria Paulista Ltda.
Rua Augusta 1200, Sao Paulo - SP, Brasil
CNPJ 12.345.678/0001-90
Nota Fiscal 5521
Data: 03/12/2026
Livros didaticos   10 x R$ 45,00   R$ 450,00
Total: R$ 450,00
""", {"issue_date": "2026-12-03"}, ["dmy"])

add("date-14", L2, """
Kauri Coast Timber Ltd
14 Queen Street, Auckland 1010, New Zealand
GST No. 123-456-789
Tax Invoice 3310
Date: 05/02/2026
Rimu fence posts   20 @ 12.50   250.00
Total NZD 250.00
""", {"issue_date": "2026-02-05"}, ["dmy"])

add("cur-14", L3, """
Uhrmacher Keller AG, Bahnhofstrasse 40, 8001 Zurich
MWST-Nr. CHE-123.456.789
Rechnung 2026-77, 14. Mai 2026
Uhrenreparatur   2 x 240.00   480.00
Rechnungsbetrag 480.00
""", {"currency": "CHF"}, ["unstated"])

add("cur-15", L3, """
Orchard Stationery Pte Ltd, 391 Orchard Road, Singapore 238872
GST Reg. No. 200012345A
Tax Invoice SG-2210, 6 June 2026
Printer paper, carton   12 @ $38.00   $456.00
Total $456.00
""", {"currency": "SGD"}, ["symbol"])

add("cur-16", L3, """
Harbourside Cafe Supplies Ltd, 22 Quay Street, Auckland
GST 123-456-789
Invoice 1180, 2 September 2026
Coffee beans, 5 kg bag   8 @ $64.00   $512.00
Total $512.00
""", {"currency": "NZD"}, ["symbol"])

add("cur-17", L3, """
Sharma Textiles Pvt. Ltd., 45 Linking Road, Mumbai 400050
GSTIN 27ABCDE1234F1Z5
Tax Invoice 2026/118, 12 August 2026
Cotton fabric, metres   120 @ Rs. 250.00   Rs. 30,000.00
Total Rs. 30,000.00
""", {"currency": "INR"}, ["symbol"])

out = sys.argv[1]
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for c in cases:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")
print(len(cases))
