"""One-off: add 200 DPI page sizes (from PDFs) to the OCR produced by the first notebook."""
import sys
from pathlib import Path
import pymupdf
from .common import read_jsonl, write_jsonl

src, pdf_dir, out = sys.argv[1:4]
rows = read_jsonl(src)
for r in rows:
    with pymupdf.open(Path(pdf_dir) / f"{r['document_id']}.pdf") as pdf:
        for p in r["pages"]:
            box = (pdf[p["page"] - 1].rect * pymupdf.Matrix(200 / 72, 200 / 72)).irect
            p["width"], p["height"] = box.width, box.height
write_jsonl(out, rows)
