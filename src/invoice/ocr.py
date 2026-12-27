"""Annotation-free OCR: every page rendered at 200 DPI grayscale."""
import argparse, time
from pathlib import Path
import numpy as np
import pymupdf
from .common import split_ids, read_jsonl, write_jsonl

DPI = 200

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "test"], required=True)
    ap.add_argument("--pdf-dir", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    from rapidocr import RapidOCR
    engine = RapidOCR()
    done = {r["document_id"]: r for r in read_jsonl(a.out)} if Path(a.out).exists() else {}
    for n, doc_id in enumerate(split_ids(a.split), 1):
        if doc_id in done and "error" not in done[doc_id]:
            continue
        start = time.time()
        try:
            pages = []
            with pymupdf.open(Path(a.pdf_dir) / f"{doc_id}.pdf") as pdf:
                for number, page in enumerate(pdf, 1):
                    pix = page.get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY, alpha=False)
                    img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
                    res = engine(img)
                    empty = res.txts is None
                    pages.append({"page": number, "width": pix.width, "height": pix.height,
                                  "texts": [] if empty else list(res.txts),
                                  "scores": [] if empty else [float(s) for s in res.scores],
                                  "boxes": [] if empty else res.boxes.tolist()})
            done[doc_id] = {"document_id": doc_id, "pages": pages,
                            "seconds": round(time.time() - start, 2)}
        except Exception as e:  # keep a record for failed documents
            done[doc_id] = {"document_id": doc_id, "pages": [], "error": repr(e)}
        write_jsonl(a.out, done.values())
        print(n, doc_id, done[doc_id].get("error", "ok"), flush=True)

if __name__ == "__main__":
    main()
