"""V10: invoice-number candidate generation and ranking. Reads OCR pages only."""
import re
from difflib import SequenceMatcher

def rect(box):
    xs, ys = [p[0] for p in box], [p[1] for p in box]
    return (min(xs), min(ys), max(xs), max(ys))

def union(a, b):
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))

def like(token, word, cut=0.8):
    return SequenceMatcher(None, token, word).ratio() >= cut

# ---------------- label detection ----------------
NEG_WORDS = ("CUSTOMER", "CUST", "ACCOUNT", "ACCT", "CONTRACT", "ORDER", "PURCHASE", "P.O",
             "PO ", "JOB", "REGISTRATION", "REGISTERED", "FEDERAL", "TAX", "VAT", "PHONE",
             "TEL", "FAX", "VENDOR", "CHECK", "SHIP", "REQUISITION", "LICENSE", "PROJECT",
             "REFERENCE", "ESTIMATE", "I.D")
NUM_RE = re.compile(r"(?:\bN[UO0]M?BER\b|\bNU[HMNW]+BER\b|\bNBR\b|\bNUM\b|\bN[O0]\b\.?|N[º°]|#)")

def invoice_word(t):
    """Regex match for 'invoice' or an OCR variant of it, else None."""
    for m in re.finditer(r"[A-Z0-9]+", t):
        w = m.group().replace("0", "O").replace("1", "I")
        if w in ("INV", "INVC") or (not w.endswith("S") and 6 <= len(w) <= 8 and like(w, "INVOICE")):
            return m
    return None

def label_kind(text):
    """Return (kind, strength) for a box that may label a value."""
    t = text.upper().strip()
    inv, num = invoice_word(t), NUM_RE.search(t)
    neg = any(re.search(r"(?<![A-Z])" + re.escape(w.strip()) + r"(?![A-Z])", t) for w in NEG_WORDS)
    if re.search(r"\b(?:DATE|DUE|TOTAL|AMOUNT|TERMS)\b", t):
        return ("neg", 1.0) if not (inv and num) else (None, 0)
    if neg and not inv:
        return ("neg", 1.0)
    if inv:
        if re.search(r"\b(?:TO|FOR)\b\s*:?$", t):
            return (None, 0)
        if num:
            return ("inv", 3.0)
        return ("inv", 2.0) if len(t.split()) <= 2 else ("inv", 0.8)
    if re.match(r"\s*BILL(?:ING)?\b", t) and num:
        return ("inv", 2.0)
    if num and len(t.split()) <= 2 and not re.search(r"\d{3}", t):
        return ("inv", 1.0)          # bare 'Number' / 'No.' is weak evidence
    return (None, 0)

def find_labels(items):
    labels = []
    for it in items:
        kind, s = label_kind(it["text"])
        if kind:
            labels.append(dict(kind=kind, s=s, rect=it["rect"], id=it["i"], text=it["text"]))
    # 'INVOICE' stacked over / beside 'NUMBER'
    for a in [l for l in labels if l["kind"] == "inv" and invoice_word(l["text"].upper())]:
        h = a["rect"][3] - a["rect"][1]
        for b in items:
            if b["i"] == a["id"] or not re.fullmatch(r"\s*(?:NUMBER|NO\.?|#)\s*:?\s*", b["text"], re.I):
                continue
            r, q = a["rect"], b["rect"]
            below = -0.5 * h < q[1] - r[3] < 1.5 * h and min(r[2], q[2]) > max(r[0], q[0])
            beside = abs((q[1] + q[3]) - (r[1] + r[3])) < h and -h < q[0] - r[2] < 3 * h
            if below or beside:
                labels.append(dict(kind="inv", s=3.0, rect=union(r, q), id=a["id"],
                                   text=a["text"] + " " + b["text"]))
    return labels

# ---------------- value cleaning and OCR correction ----------------
def clean(v):
    v = re.sub(r"^[\s:.,;=|_-]+(?=[A-Za-z0-9#])", "", v.strip())
    v = re.sub(r"^(?:N[º°]|N[Oo]\.)\s*:?\s*", "", v)
    return re.sub(r"[\s:;,.]+$", "", v)

def correct(v):
    """Pattern-supported fixes only. Returns (value, list of corrections)."""
    log = []
    new = re.sub(r"(?<=\d)[OQ](?=\d)", "0", v)
    new = re.sub(r"(?<=\d)[Il|](?=\d)", "1", new)
    if new != v:
        log.append({"rule": "confusable letter between digits", "before": v, "after": new})
    new2 = re.sub(r"(?<=\d{3})=(?=\d)", "-", new)
    if new2 != new:
        log.append({"rule": "'=' between digits read as '-'", "before": new, "after": new2})
    return new2, log

# ---------------- candidate generation ----------------
LABEL_PREFIX = re.compile(
    r"(?:\b(?:INV[O0][IY]CE|INVOICE|INYOICE|INVC|INV|BILLING)(?![A-Z])\.*)"
    r"\s*(?:(?:NUMBER|NUHBER|NBR|NO\b|N[º°])\.?)?"
    r"(?:\s*#(?=[\s:.]))?"        # '#' followed by space belongs to the label
    r"\s*[:.]*", re.I)

def generate(pages):
    cands, per_page = [], {}
    for page in pages:
        items = [dict(i=i, text=t.strip(), score=float(s), rect=rect(b))
                 for i, (t, s, b) in enumerate(zip(page["texts"], page["scores"], page["boxes"]))]
        per_page[page["page"]] = find_labels(items)

        def add(raw, source, box, conf, ids, prefix=""):
            v = clean(raw)
            if not v or len(v) > 40 or not re.search(r"\d", v):
                return
            val, log = correct(v)
            cands.append(dict(value=val, raw=raw, source=source, rect=box, conf=conf,
                              page=page["page"], ids=ids, prefix=prefix, corrections=log,
                              box_text=" | ".join(items[i]["text"] for i in ids)))

        for it in items:
            t, i = it["text"], it["i"]
            add(t, "box", it["rect"], it["score"], [i])
            for m in LABEL_PREFIX.finditer(t):
                add(t[m.end():], "inline", it["rect"], it["score"], [i], t[:m.end()])
            m = re.match(r"^[^0-9]*?(?:NUMBER|N[O0]\b\.?|N[º°])\s*[:#.]*\s*", t, re.I)
            if m:
                add(t[m.end():], "inline", it["rect"], it["score"], [i], t[:m.end()])
            parts = t.split()
            if len(parts) > 1:
                for p in parts:
                    add(p, "token", it["rect"], it["score"], [i])
        # neighbouring boxes on one line
        for a in items:
            h = a["rect"][3] - a["rect"][1]
            for b in items:
                gap = b["rect"][0] - a["rect"][2]
                dy = abs((a["rect"][1] + a["rect"][3]) - (b["rect"][1] + b["rect"][3])) / 2
                if a["i"] != b["i"] and -0.3 * h < gap < 1.2 * h and dy < 0.4 * h \
                        and len(a["text"]) <= 15 and len(b["text"]) <= 15 \
                        and label_kind(a["text"])[0] is None and re.search(r"\d", b["text"]):
                    add(a["text"] + " " + b["text"], "merged", union(a["rect"], b["rect"]),
                        min(a["score"], b["score"]), [a["i"], b["i"]])
    return cands, per_page

# ---------------- features and rule-based ranking ----------------
def proximity(label, c):
    """(relation, closeness 0..1) of a candidate to a label box."""
    l, r = label["rect"], c["rect"]
    h = max(l[3] - l[1], 1)
    dy = ((r[1] + r[3]) - (l[1] + l[3])) / 2 / h
    gap = (r[0] - l[2]) / h
    if abs(dy) < 0.8 and -0.5 < gap < 14:
        return "right", max(0, 1 - max(gap, 0) / 16 - abs(dy) / 3)
    vgap = (r[1] - l[3]) / h
    off = max(0, max(l[0], r[0]) - min(l[2], r[2])) / h     # horizontal non-overlap
    if -0.4 < vgap < 3.5 and off < 2.5 and dy > 0.6:
        return "below", max(0, 1 - max(vgap, 0) / 4 - off / 4)
    return None, 0

def features(c, labels):
    v, u = c["value"], c["value"].upper()
    right = below = inline = inline_ref = neg = 0.0
    for l in labels:
        if l["id"] in c["ids"]:
            continue
        rel, close = proximity(l, c)
        if not rel:
            continue
        score = close * (l["s"] if l["kind"] == "inv" else 1.0)
        if l["kind"] == "neg":
            neg = max(neg, close)
        elif rel == "right":
            right = max(right, score)
        else:
            below = max(below, score)
    if c["source"] == "inline":
        kind, s = label_kind(c["prefix"])
        before = c["prefix"].upper()
        inv = invoice_word(before)
        words_before = len(re.findall(r"[A-Z]{2,}", before[:inv.start()])) if inv else 0
        other_field = re.match(r"\s*(?:DATE|DUE|TOTAL|AMOUNT|TERMS)\b", u)
        if kind == "neg" or other_field or re.search(r"\b(?:CUSTOMER|ACCOUNT|ORDER|CONTRACT)\b", before):
            neg = 1.0
        elif words_before >= 2 or (words_before and len(c["box_text"].split()) > 5):
            inline_ref = 1.0          # prose that mentions some invoice
        else:
            inline = max(s, 2.0 if inv else s)
    if c["source"] != "inline" and label_kind(c["box_text"])[0] == "neg":
        neg = 1.0
    digits = sum(ch.isdigit() for ch in v)
    words = v.split()
    return {
        "right": right, "below": below, "inline": inline, "inline_ref": inline_ref, "neg": neg,
        "conf": c["conf"],
        "date": float(bool(re.search(r"\b\d{1,2}\s*[/.-]\s*\d{1,2}\s*[/.-]\s*\d{2,4}\b", v) or
                      re.search(r"(?:JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)[A-Z]*\.?\s*\d", u))),
        "money": float(bool(re.search(r"\$|\d\.\d{2}\b|\d,\d{3}\b|%", v))),
        "phone": float(bool(re.search(r"\(\d{3}\)|\b\d{3}[- .]\d{3}[- .]\d{4}\b|\b\d{3}-\d{4}\b", v))),
        "taxid": float(bool(re.fullmatch(r"\d{2}-\d{7}", v))),
        "address": float(bool(re.search(r"\bBOX\b|\b[A-Z]{2}\.?\s*\d{5}\b|\b\d{5}-\d{4}\b|STREET|AVENUE|\bAVE\b|\bRD\b|SUITE|DRIVE", u))),
        "prose": float(max(0, len(words) - 2)),
        "letters_heavy": float(digits / max(len(re.sub(r"\W", "", v)), 1) < 0.45),
        "short": float(digits <= 2),
        "good_len": float(4 <= len(v) <= 14 and len(words) <= 2),
        "lead_zero": float(v.startswith("0")),
        "token": float(c["source"] == "token"),
        "merged": float(c["source"] == "merged"),
        "later_page": float(c["page"] > 1),
        "top": float(c["rect"][1] < 600),
    }

WEIGHTS = {"right": 2.0, "below": 1.7, "inline": 2.2, "inline_ref": -2.0, "neg": -3.0,
           "conf": 1.0, "date": -5.0, "money": -3.0, "phone": -4.0, "taxid": -3.0,
           "address": -4.0, "prose": -1.2, "letters_heavy": -2.0, "short": -1.5,
           "good_len": 1.0, "lead_zero": 0.4, "token": -0.6, "merged": -0.8,
           "later_page": -0.5, "top": 0.5}
THRESHOLD = 2.0   # abstain below this

def rule_score(f):
    return sum(WEIGHTS[k] * f[k] for k in WEIGHTS)

def candidates_with_features(pages):
    cands, labels = generate(pages)
    for c in cands:
        c["features"] = features(c, labels[c["page"]])
    return cands

def extract_invoice_number_v10(pages):
    cands = candidates_with_features(pages)
    for c in cands:
        c["rank_score"] = rule_score(c["features"])
    cands.sort(key=lambda c: (-c["rank_score"], c["page"], c["rect"][1], c["rect"][0]))
    best = cands[0] if cands and cands[0]["rank_score"] >= THRESHOLD else None
    return best, cands
