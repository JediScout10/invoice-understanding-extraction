"""Value normalization shared by extraction and scoring."""
import re
from datetime import date
from .normalize import normalize_invoice_number

MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()

def norm_date(s):
    u = s.upper()
    m = re.search(r"(?<!\d)(\d{1,2})\s*[/.\-]\s*(\d{1,2})\s*[/.\-]\s*(\d{4}|\d{2})(?!\d)", u)
    name = r"(JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)[A-Z]*"
    if m:
        mo, d, y = map(int, m.groups())
        if mo > 12:
            mo, d = d, mo
    elif m := re.search(name + r"\.?\s*(\d{1,2})(?!\d)\s*,?\s*(\d{4}|\d{2})", u):
        mo, d, y = MONTHS.index(m[1]) + 1, int(m[2]), int(m[3])
    elif m := re.search(r"(\d{1,2})[\s\-]*" + name + r"[\s\-.,]*(\d{4}|\d{2})", u):
        d, mo, y = int(m[1]), MONTHS.index(m[2]) + 1, int(m[3])
    else:
        return None
    if y < 100:
        y += 1900 if y > 30 else 2000
    try:
        return date(y, mo, d).isoformat()
    except ValueError:
        return None

def norm_amount(s):
    t = re.sub(r"[^\d.,\-]", "", s).strip(".,-")
    if not re.search(r"\d", t):
        return None
    m = re.fullmatch(r"(.*?)[.,](\d{2})", t)
    whole, cents = (m[1], m[2]) if m else (t, "00")
    whole = re.sub(r"[.,\-]", "", whole) or "0"
    return f"{int(whole)}.{cents}"

def norm_po(s):
    return re.sub(r"\s+", "", s.upper()).strip(".:;,") or None

def normalize(field, value):
    if value is None:
        return None
    if field == "invoice_date":
        return norm_date(value) or value.strip().upper()
    if field in ("total_amount", "amount_due"):
        return norm_amount(value) or value.strip().upper()
    if field == "purchase_order":
        return norm_po(value)
    return normalize_invoice_number(value)
