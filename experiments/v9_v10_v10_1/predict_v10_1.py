import json, sys
sys.path.insert(0, "src")
from ocr_io import load_ocr
from v10_1 import extract_invoice_number_v10_1
with open("outputs/v10_1/predictions.jsonl", "w") as f:
    for d, pages in load_ocr(sys.argv[1]).items():
        b = extract_invoice_number_v10_1(pages)
        keys = ("raw", "page", "rect", "ocr_box", "box_estimated", "conf", "source", "rank_score", "corrections")
        f.write(json.dumps({"id": d, "invoice_number": b and b["value"],
                            **({k: b[k] for k in keys} if b else {})}) + "\n")
