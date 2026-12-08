"""Eval cases for extract_invoice. Each: name, text, expect.

expect is either {"error": True} (InvoiceError wanted) or a dict of any of:
supplier_contains, invoice_number, issue_date, currency, lines_total, total, status.
Only the keys given are checked.
"""

CASES = []


def case(name, text, **expect):
    CASES.append({"name": name, "text": text.strip("\n"), "expect": expect})


case("simple_eur_ok", """
Brightwell Paper Ltd
Invoice No: BP-2291
Date: 2 October 2026
12 x A4 paper, box @ EUR 24.50 = 294.00
1 x Delivery @ EUR 15.00 = 15.00
Total due: EUR 309.00
""", supplier_contains="Brightwell", invoice_number="BP-2291", issue_date="2026-10-02",
     currency="EUR", lines_total="309.00", total="309.00", status="ok")

case("euro_symbol_italian_date", """
Ferramenta Rossi S.r.l. - Via Roma 12, 20100 Milano (Italia)
FATTURA n. 2026/0457
Data: 02/10/2026
Descrizione              Q.tà   Prezzo    Importo
Viti inox M6 (conf.)       10   € 3,20    € 32,00
Chiave inglese              2   € 11,50   € 23,00
Totale da pagare: € 55,00
""", supplier_contains="Rossi", invoice_number="2026/0457", issue_date="2026-10-02",
     currency="EUR", lines_total="55.00", total="55.00", status="ok")

case("us_date_usd", """
Lone Star Office Supply, Inc.
Austin, Texas, USA
INVOICE #LS-88213
Invoice date: 10/02/2026
Item                 Qty   Unit     Amount
Stapler               4    $12.00   $48.00
Staples (box)        10    $2.50    $25.00
Amount due: $73.00
""", supplier_contains="Lone Star", invoice_number="LS-88213", issue_date="2026-10-02",
     currency="USD", lines_total="73.00", total="73.00", status="ok")

case("german_dotted_date", """
Müller Werkzeug GmbH, Stuttgart
Rechnung Nr. 100342
Rechnungsdatum: 03.11.2026
Pos. 1: Bohrer-Set, 3 Stück à 18,90 EUR = 56,70 EUR
Pos. 2: Versand, 1 à 6,90 EUR = 6,90 EUR
Rechnungsbetrag: 63,60 EUR
""", supplier_contains="Müller", invoice_number="100342", issue_date="2026-11-03",
     currency="EUR", lines_total="63.60", total="63.60", status="ok")

case("thousands_separators_comma_decimal", """
Industrias Metálicas Ibérica S.L., Bilbao
Factura 2026-1180
Fecha: 15/09/2026
Perfil de acero, 2 unidades x 1.234,50 EUR = 2.469,00 EUR
Transporte, 1 x 130,00 EUR = 130,00 EUR
Total a pagar: 2.599,00 EUR
""", invoice_number="2026-1180", issue_date="2026-09-15", currency="EUR",
     lines_total="2599.00", total="2599.00", status="ok")

case("gbp_pound_sign", """
Thames Valley Stationers Ltd, Reading, UK
Invoice: TV/5531
Date: 14/10/2026
50 x Ring binders @ £1.80 each   £90.00
20 x Marker pens @ £0.95 each    £19.00
TOTAL £109.00
""", invoice_number="TV/5531", issue_date="2026-10-14", currency="GBP",
     lines_total="109.00", total="109.00", status="ok")

case("currency_inferred_sek", """
Nordisk Verktyg AB, Göteborg
Faktura 7741
Fakturadatum: 2026-08-20
3 st Skruvdragare à 450,00 kr = 1350,00 kr
Att betala: 1350,00 kr
""", invoice_number="7741", issue_date="2026-08-20", currency="SEK",
     lines_total="1350.00", total="1350.00", status="ok")

case("fractional_hours", """
Kestrel Consulting LLP
Invoice KC-0042          Date: 5 November 2026
Currency: GBP
Consulting, 7.5 hours @ 120.00/hour     900.00
Travel time, 1.25 hours @ 60.00/hour     75.00
Total due: GBP 975.00
""", invoice_number="KC-0042", issue_date="2026-11-05", currency="GBP",
     lines_total="975.00", total="975.00", status="ok")

case("fractional_metres_rounding", """
Cavi & Co. S.p.A., Torino
Fattura 3310 del 12/11/2026
Cavo rame 3x1.5, 12,5 m a 2,35 EUR/m
Totale: 29,38 EUR
""", invoice_number="3310", issue_date="2026-11-12", currency="EUR",
     lines_total="29.38", total="29.38", status="ok")

case("rounding_half_up", """
Greenfield Seeds Ltd
Invoice GS-77, 1 March 2026
Wire, 3 m @ EUR 0.335 per m
Total due EUR 1.01
""", invoice_number="GS-77", issue_date="2026-03-01", currency="EUR",
     lines_total="1.01", total="1.01", status="ok")

case("discount_line_negative", """
Alpine Outfitters AG, Zürich
Invoice 20261007
Date: 7 October 2026
Currency: CHF
2 x Rucksack @ 180.00           360.00
1 x Loyalty discount @ -36.00   -36.00
Total due: CHF 324.00
""", invoice_number="20261007", issue_date="2026-10-07", currency="CHF",
     lines_total="324.00", total="324.00", status="ok")

case("credit_note_negative", """
Brightwell Paper Ltd
CREDIT NOTE CN-118
Date: 9 October 2026
Returned: 5 x A4 paper, box at EUR 24.50 = -122.50
Total credit: EUR -122.50
""", issue_date="2026-10-09", currency="EUR",
     lines_total="-122.50", total="-122.50", status="ok")

case("vat_separate_net_vat_total", """
Ferramenta Rossi S.r.l.
Fattura n. 991
Data: 20/10/2026
Descrizione           Q.tà  Prezzo   Importo
Trapano               1     EUR 100,00   EUR 100,00
Imponibile: EUR 100,00
IVA 22%: EUR 22,00
Totale fattura: EUR 122,00
""", invoice_number="991", issue_date="2026-10-20", currency="EUR",
     total="122.00", status="ok")

case("vat_uk_net_vat_gross", """
Thames Valley Stationers Ltd
Invoice TV/6001      Date: 01/11/2026
10 x Desk lamp @ GBP 25.00     250.00
Subtotal               GBP 250.00
VAT @ 20%              GBP  50.00
Total due              GBP 300.00
""", invoice_number="TV/6001", issue_date="2026-11-01", currency="GBP",
     total="300.00", status="ok")

case("vat_inclusive_lines_ok", """
Café Lumière SARL, Lyon
Facture F-2026-310
Date : 18/10/2026
Traiteur, 4 x 25,00 EUR TTC = 100,00 EUR
Total TTC : 100,00 EUR (dont TVA 10% : 9,09 EUR)
""", invoice_number="F-2026-310", issue_date="2026-10-18", currency="EUR",
     total="100.00", status="ok")

case("printed_total_wrong_is_mismatch", """
Brightwell Paper Ltd
Invoice BP-3000    Date: 3 November 2026
10 x A4 paper, box @ EUR 24.50 = 245.00
1 x Delivery @ EUR 15.00 = 15.00
Total due: EUR 270.00
""", currency="EUR", lines_total="260.00", total="270.00", status="mismatch")

case("line_amount_misprinted_is_mismatch", """
Lone Star Office Supply, Inc., Austin TX
Invoice #LS-90001   Date: 11/03/2026
3 x Desk chair @ $85.00 = $245.00
Amount due: $245.00
""", currency="USD", lines_total="255.00", total="245.00", status="mismatch")

case("empty_line_description", """
Kestrel Consulting LLP
Invoice KC-0043   Date: 6 November 2026
GBP
1.   (no description)   2 x 50.00 = 100.00
Total: GBP 100.00
""", invoice_number="KC-0043", currency="GBP", lines_total="100.00",
     total="100.00", status="ok")

case("many_lines", """
Warehouse Direct Ltd, Leeds
Invoice WD-1001   Date: 22 September 2026
1  Pallet wrap          4 x 7.25   = 29.00
2  Tape, brown          12 x 1.10  = 13.20
3  Labels, roll         6 x 3.50   = 21.00
4  Bubble wrap, 50m     2 x 18.40  = 36.80
5  Cartons, 20 pack     5 x 9.99   = 49.95
6  Delivery             1 x 8.00   = 8.00
Total GBP 157.95
""", invoice_number="WD-1001", issue_date="2026-09-22", currency="GBP",
     lines_total="157.95", total="157.95", status="ok")

case("noisy_email_wrapper", """
From: billing@harborfreight.example
Subject: Your invoice HF-5520
Hi team, please find our invoice below. Payment terms 30 days.

HARBOR FREIGHT LOGISTICS B.V., Rotterdam
Invoice number: HF-5520
Invoice date: 12-10-2026
Container handling, 2 x EUR 410.00 = EUR 820.00
Customs paperwork, 1 x EUR 65.00 = EUR 65.00
Amount payable: EUR 885.00

Kind regards, Accounts
""", supplier_contains="Harbor", invoice_number="HF-5520", issue_date="2026-10-12",
     currency="EUR", lines_total="885.00", total="885.00", status="ok")

case("iso_date_and_lowercase_text", """
acme widgets inc.
invoice id: aw-0007
issued 2026-12-01
widgets: 100 pcs at usd 0.25 each, 25.00
please pay usd 25.00
""", invoice_number="aw-0007", issue_date="2026-12-01", currency="USD",
     lines_total="25.00", total="25.00", status="ok")

case("empty_text", "", error=True)
case("whitespace_text", "  \n\t \n", error=True)

case("not_an_invoice", """
Hi Daniele, thanks for the lovely dinner last night! Let's meet again next
week, maybe Thursday? Bring the book you mentioned. Cheers, Marta
""", error=True)

case("no_invoice_number", """
Brightwell Paper Ltd
Date: 2 October 2026
12 x A4 paper, box @ EUR 24.50 = 294.00
Total due: EUR 294.00
""", error=True)

case("no_lines_only_total", """
Brightwell Paper Ltd
Invoice BP-2400    Date: 2 October 2026
Total due: EUR 500.00
""", error=True)
