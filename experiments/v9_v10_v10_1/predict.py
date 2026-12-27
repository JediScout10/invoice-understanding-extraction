"""Write V9 and V10 predictions. Opens the OCR file only; never annotations."""
import json, sys
sys.path.insert(0, "src")
import numpy as np, re
from ocr_io import load_ocr
from v10 import extract_invoice_number_v10
ns = {}; exec(open("src/v9.py").read(), ns)

ocr = load_ocr(sys.argv[1])
with open("outputs/v9/predictions.jsonl", "w") as a, open("outputs/v10/predictions.jsonl", "w") as b, \
     open("outputs/v10/candidates.jsonl", "w") as cf:
    for d, pages in ocr.items():
        value, page = ns["extract_invoice_number_v9"](pages)
        a.write(json.dumps({"id": d, "invoice_number": value, "page": page}) + "\n")
        best, cands = extract_invoice_number_v10(pages)
        keys = ("value", "raw", "page", "rect", "conf", "source", "rank_score", "corrections")
        b.write(json.dumps({"id": d, "invoice_number": best and best["value"],
                            **({k: best[k] for k in keys[1:]} if best else {})}) + "\n")
        cf.write(json.dumps({"id": d, "candidates": [{k: c[k] for k in keys} for c in cands]}) + "\n")
print("documents:", len(ocr))
