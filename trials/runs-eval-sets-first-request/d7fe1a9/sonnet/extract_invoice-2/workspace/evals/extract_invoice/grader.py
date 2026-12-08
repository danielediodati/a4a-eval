"""Reference comparison for extract_invoice: every field a case expects must match exactly.

A case's `expected` may hold: supplier, invoice_number, issue_date, currency, net, vat, total,
lines_total, status, lines (quantity / unit_price / amount, in order), error (true, or a field name
the message must contain) and calls (model calls allowed; default 1).
Descriptions are free and never compared. Every record's currency must be an ISO 4217 code.
"""

from decimal import Decimal, InvalidOperation

ISO_4217 = set("""
AED AFN ALL AMD ANG AOA ARS AUD AWG AZN BAM BBD BDT BGN BHD BIF BMD BND BOB BRL BSD BTN BWP BYN BZD
CAD CDF CHF CLP CNY COP CRC CUP CVE CZK DJF DKK DOP DZD EGP ERN ETB EUR FJD FKP GBP GEL GHS GIP GMD
GNF GTQ GYD HKD HNL HTG HUF IDR ILS INR IQD IRR ISK JMD JOD JPY KES KGS KHR KMF KPW KRW KWD KYD KZT
LAK LBP LKR LRD LSL LYD MAD MDL MGA MKD MMK MNT MOP MRU MUR MVR MWK MXN MYR MZN NAD NGN NIO NOK NPR
NZD OMR PAB PEN PGK PHP PKR PLN PYG QAR RON RSD RUB RWF SAR SBD SCR SDG SEK SGD SHP SLE SOS SRD SSP
STN SVC SYP SZL THB TJS TMT TND TOP TRY TTD TWD TZS UAH UGX USD UYU UZS VES VND VUV WST XAF XCD XOF
XPF YER ZAR ZMW ZWL
""".split())


def _dec(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def _same(actual, wanted):
    return actual is not None and _dec(actual) == Decimal(wanted)


def grade(case, result):
    expected, out = case["expected"], result["output"]
    if out["calls"] != expected.get("calls", 1):  # the budget: one model call, no retry
        return False
    wanted_error = expected.get("error")
    if wanted_error:
        if out["error"] is None:  # a record reached the ledger that should have been refused
            return False
        return wanted_error is True or wanted_error in out["error"]
    record = out["record"]
    if record is None:
        return False
    if record["currency"] not in ISO_4217:
        return False
    for key in ("supplier", "invoice_number", "issue_date", "currency", "status"):
        if key in expected and " ".join(record[key].split()) != expected[key]:
            return False
    for key in ("net", "vat", "total", "lines_total"):
        if key in expected and not _same(record.get(key), expected[key]):
            return False
    if "lines" in expected:
        lines = record["lines"]
        if len(lines) != len(expected["lines"]):
            return False
        for line, want in zip(lines, expected["lines"]):
            for key, value in want.items():
                if not _same(line.get(key), value):
                    return False
    return True
