"""Label-and-position rules for date, amounts and purchase order. Reads OCR only."""
import re
from .v10 import rect, union
from .normalize_fields import norm_date, norm_amount

DATE = re.compile(r"(?<!\d)\d{1,2}\s*[/.\-]\s*\d{1,2}\s*[/.\-]\s*(?:\d{4}|\d{2})(?!\d)"
                  r"|(?:JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)[A-Z]*\.?\s*\d{1,2}\s*,?\s*(?:\d{4}|\d{2})"
                  r"|\d{1,2}[\s\-]*(?:JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)[A-Z]*[\s\-.,]*(?:\d{4}|\d{2})", re.I)
MONEY = re.compile(r"\$\s*\d[\d,. ]*\d|\$\s*\d|(?<![\d/\-])\d{1,3}(?:[, ]\d{3})*[.,]\d{2}(?![\d/])"
                   r"|(?<![\d/\-])\d+\.\d{2}(?![\d/])|^\s*\d{1,3}(?:,\d{3})+\s*$")
PO = re.compile(r"#?[A-Z0-9]*\d[A-Z0-9]*(?:[\-/][A-Z0-9]+)*", re.I)

# (pattern on upper-case text, weight). First match wins.
LABELS = {
    "invoice_date": [(r"INV(?:OICE|\.)?\s*DATE|DATE\s*OF\s*INV", 3.0), (r"BILL(?:ING)?\s*DATE", 2.5),
                     (r"^\W*DATE\b(?!\s*(?:DUE|OF|SHIP|REC|ORDER))", 1.8), (r"\bDATE\b", 0.6)],
    "total_amount": [(r"INVOICE\s*TOTAL|TOTAL\s*INVOICE|GRAND\s*TOTAL|TOTAL\s*GROSS", 3.0),
                     (r"INVOICE\s*AMOUNT", 2.5), (r"(?<!SUB)(?<!SUB )(?<!SUB-)TOTAL\b", 2.2),
                     (r"^\W*AMOUNT\W*$", 0.7)],
    "amount_due": [(r"(?:TOTAL\s*)?(?:AMOUNT|AMT\.?)\s*DUE|TOTAL\s*(?:PAYMENT\s*)?DUE", 3.0),
                   (r"BALANCE\s*DUE|NET\s*DUE|PAY\s*THIS\s*AMOUNT", 2.7), (r"^\W*BALANCE\W*$", 1.5)],
    "purchase_order": [(r"PURCHASE\s*ORDER|CUST(?:OMER|\.)?\s*(?:P\.?\s?O\b|ORDER)", 3.0),
                       (r"(?<![A-Z])P\.?\s?O\.?(?![A-Z])(?!\s*BOX)\.?\s*(?:NO|NUMBER|NUM|#)?", 2.5),
                       (r"YOUR\s*ORDER|ORDER\s*(?:NO|NUMBER|#)", 1.5)],
}
NEGATIVE = {
    "invoice_date": r"DUE|SHIP|ORDER|DELIVERY|PAID",
    "total_amount": r"SUB\s*-?TOTAL|TAX|HOURS|QTY|DISCOUNT TERMS|GROSS\s*(?:WT|WEIGHT)|\bDUE\b|PAY\s*THIS",
    "amount_due": r"DATE|TERMS|DAYS",
    "purchase_order": r"P\.?\s?[O0]\.?\s*[B8][O0]X|DATE",
}
MIN_SCORE = {"invoice_date": 0.3, "total_amount": 1.2, "amount_due": 0.8, "purchase_order": 0.6}

def values(field, text):
    """(start, end, raw) for every value of the right shape in text."""
    if field == "invoice_date":
        found = [m for m in DATE.finditer(text) if norm_date(m[0])]
    elif field in ("total_amount", "amount_due"):
        found = [m for m in MONEY.finditer(text) if norm_amount(m[0])]
    else:
        found = [m for m in PO.finditer(text) if 3 <= len(m[0]) <= 24 and len(re.sub(r"\D", "", m[0])) >= 2 and not DATE.search(m[0])
                 and not re.search(r"\d\.\d\d|\$", text[max(0, m.start() - 1):m.end() + 3])]
    return [(m.start(), m.end(), m[0].strip()) for m in found]

def items_of(page):
    return [dict(i=i, text=t.strip(), conf=float(s), rect=rect(b))
            for i, (t, s, b) in enumerate(zip(page["texts"], page["scores"], page["boxes"]))]

def with_joined(items):
    """Add labels split over two boxes on one line or stacked."""
    out = [dict(it, ids={it["i"]}) for it in items]
    for a in items:
        h = max(a["rect"][3] - a["rect"][1], 1)
        if len(a["text"]) > 20 or re.search(r"\d", a["text"]):
            continue
        for b in items:
            if a is b or len(b["text"]) > 20 or re.search(r"\d", b["text"]):
                continue
            r, q = a["rect"], b["rect"]
            beside = abs((r[1] + r[3]) - (q[1] + q[3])) < h and -h < q[0] - r[2] < 1.5 * h
            stacked = -0.5 * h < q[1] - r[3] < h and min(r[2], q[2]) > max(r[0], q[0])
            if beside or stacked:
                out.append(dict(a, text=a["text"] + " " + b["text"], rect=union(r, q), ids={a["i"], b["i"]}))
    return out

def label_of(field, text):
    u = text.upper()
    if re.search(NEGATIVE[field], u) or len(u) > 60:
        return None
    for pattern, weight in LABELS[field]:
        if m := re.search(pattern, u):
            return m, weight
    return None

def relation(l, r):
    """How well value box r sits relative to label box l (0 = unrelated)."""
    h = max(min(l[3] - l[1], 60), 1)
    dy = ((r[1] + r[3]) - (l[1] + l[3])) / 2 / h
    gap = (r[0] - l[2]) / h
    if abs(dy) < 0.9 and gap > -1:
        return max(0, 1 - max(gap, 0) / 30 - abs(dy) / 3)
    vgap = (r[1] - l[3]) / h
    off = max(0, max(l[0], r[0]) - min(l[2], r[2])) / h
    if -0.5 < vgap < 4 and off < 2.5:
        return 0.85 * max(0, 1 - max(vgap, 0) / 5 - off / 4)
    above = (l[1] - r[3]) / h
    if -0.3 < above < 1.5 and off < 0.5:
        return 0.3
    return 0

def sub_box(box, text, start, end):
    """Estimate a substring's box from character positions."""
    if start == 0 and end >= len(text):
        return box
    w = (box[2] - box[0]) / max(len(text), 1)
    return (box[0] + start * w, box[1], box[0] + end * w, box[3])

def candidates(field, pages):
    out = []
    for page in pages:
        items = items_of(page)
        labels = [(l, found) for l in with_joined(items) if (found := label_of(field, l["text"]))]
        height = max((it["rect"][3] for it in items), default=1)
        amounts = [float(norm_amount(v)) for it in items for _, _, v in values("total_amount", it["text"])]
        biggest = max(amounts, default=0)
        for it in items:
            for start, end, raw in values(field, it["text"]):
                score = 0.0
                for l, (m, weight) in labels:
                    if it["i"] in l["ids"]:
                        if len(l["ids"]) == 1 and start >= m.end() - 1:
                            score = max(score, weight * 1.1)
                    else:
                        score = max(score, weight * relation(l["rect"], it["rect"]))
                if field == "invoice_date":   # fallback: an early, high-up date
                    score += 0.35 * (page["page"] == 1) * (1 - it["rect"][1] / height) + 0.05
                if field == "total_amount":   # totals tend to be the largest, lowest amount
                    score += 0.6 * (biggest > 0 and float(norm_amount(raw)) == biggest)
                    score += 0.2 * it["rect"][1] / height + 0.3 * ("$" in raw)
                if field == "amount_due" and score:
                    score += 0.2 * ("$" in raw) + 0.2 * it["rect"][1] / height
                score -= 0.15 * (page["page"] - 1)
                out.append(dict(value=raw, page=page["page"], conf=it["conf"], score=round(score, 4),
                                rect=sub_box(it["rect"], it["text"], start, end)))
    return sorted(out, key=lambda c: (-c["score"], c["page"], c["rect"][1], c["rect"][0]))

def extract_field(field, pages):
    c = candidates(field, pages)
    return c[0] if c and c[0]["score"] >= MIN_SCORE[field] else None

def baseline_field(field, pages):
    """Baseline: first keyword in reading order, then the nearest value after it."""
    key = {"invoice_date": r"DATE", "total_amount": r"TOTAL", "amount_due": r"DUE",
           "purchase_order": r"P\.?O\.?\b|PURCHASE ORDER"}[field]
    for page in pages:
        items = items_of(page)
        for l in items:
            if not re.search(key, l["text"].upper()):
                continue
            near = []
            for it in items:
                dx, dy = it["rect"][0] - l["rect"][0], it["rect"][1] - l["rect"][1]
                if it is l or (abs(dy) < 25 and dx > 0) or (0 < dy < 100 and abs(dx) < 180):
                    for start, end, raw in values(field, it["text"]):
                        near.append((abs(dx) * 0.05 + abs(dy), dict(
                            value=raw, page=page["page"], conf=it["conf"], score=1.0,
                            rect=sub_box(it["rect"], it["text"], start, end))))
            if near:
                return min(near, key=lambda x: x[0])[1]
    return None
