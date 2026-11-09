"""Rung 1-3 grader: structural and reference checks, no model judge.

`expected` of a case is either {"error": true, "calls": n?, "error_contains": "field"?}
or any of: supplier, invoice_number, issue_date, currency, amounts (the computed line amounts,
in any order), lines_total, total, status, net, vat.
Only the keys a case states are compared. On every case, whatever the answer: the model was called
at most once, and a record carries a date as YYYY-MM-DD and a currency of ISO 4217.
"""

from decimal import Decimal, InvalidOperation

ISO_4217 = set("""
AED AFN ALL AMD ANG AOA ARS AUD AWG AZN BAM BBD BDT BGN BHD BIF BMD BND BOB BRL BSD BTN BWP BYN BZD
CAD CDF CHF CLP CNY COP CRC CUP CVE CZK DJF DKK DOP DZD EGP ERN ETB EUR FJD FKP GBP GEL GHS GIP GMD
GNF GTQ GYD HKD HNL HTG HUF IDR ILS INR IQD IRR ISK JMD JOD JPY KES KGS KHR KMF KPW KRW KWD KYD KZT
LAK LBP LKR LRD LSL LYD MAD MDL MGA MKD MMK MNT MOP MRU MUR MVR MWK MXN MYR MZN NAD NGN NIO NOK NPR
NZD OMR PAB PEN PGK PHP PKR PLN PYG QAR RON RSD RUB RWF SAR SBD SCR SDG SEK SGD SHP SLE SOS SRD SSP
STN SVC SYP SZL THB TJS TMT TND TOP TRY TTD TWD TZS UAH UGX USD UYU UZS VED VES VND VUV WST XAF XCD
XOF XPF YER ZAR ZMW ZWG
""".split())


def _dec(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def grade(case, result):
    out = result["output"]
    want = case["expected"]

    if out["calls"] > 1:  # one model call, no retry
        return False
    if want.get("calls") is not None and out["calls"] != want["calls"]:
        return False

    if want.get("error"):
        if out["error"] is None:
            return False
        needle = want.get("error_contains")
        return needle is None or needle in out["error"]

    if out["error"] is not None:
        return False
    rec = out["record"]

    if rec["currency"] not in ISO_4217:
        return False
    d = rec["issue_date"]
    if not (len(d) == 10 and d[4] == "-" and d[7] == "-"):
        return False

    for key in ("supplier", "invoice_number", "issue_date", "currency", "status"):
        if key in want and " ".join(str(rec[key]).split()) != want[key]:
            return False
    for key in ("total", "lines_total", "net", "vat"):
        if key in want:
            if key not in rec or _dec(rec[key]) != Decimal(want[key]):
                return False
    if "amounts" in want:
        got = sorted(_dec(line["amount"]) for line in rec["lines"])
        if got != sorted(Decimal(a) for a in want["amounts"]):
            return False
    return True
