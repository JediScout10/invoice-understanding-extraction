"""V10.1 = V10 ranking, unchanged, plus (a) threshold 2.6 and (b) a tighter value box."""
from .v10 import extract_invoice_number_v10, clean

THRESHOLD = 2.6

def value_box(c, texts):
    """Estimate the value's part of an OCR box by character position."""
    x1, y1, x2, y2 = c["rect"]
    if c["source"] == "merged":
        return c["rect"], False
    text, s = texts[c["ids"][0]].strip(), clean(c["raw"])
    i = text.rfind(s)
    if i < 0 or s == text:
        return c["rect"], False
    w = (x2 - x1) / len(text)
    return (x1 + i * w, y1, x1 + (i + len(s)) * w, y2), True

def extract_invoice_number_v10_1(pages):
    _, cands = extract_invoice_number_v10(pages)
    if not cands or cands[0]["rank_score"] < THRESHOLD:
        return None
    best = dict(cands[0])
    texts = next(p["texts"] for p in pages if p["page"] == best["page"])
    best["ocr_box"] = best["rect"]
    best["rect"], best["box_estimated"] = value_box(best, texts)
    return best
