"""OCR JSONL -> extraction records and grounded proposals. Never reads annotations."""
import argparse
from .common import FIELDS, split_ids, read_jsonl, write_jsonl
from .normalize_fields import normalize
from .fields import extract_field, baseline_field, candidates
from .v10 import candidates_with_features, rule_score
from .v10_1 import extract_invoice_number_v10_1
from .v9 import extract_invoice_number_v9

VERSION = {"final": "final-rules-1.0", "baseline": "baseline-1.0"}
SOURCE = "https://www.industrydocuments.ucsf.edu/docs/"

def predict(field, pages, approach):
    if field != "invoice_number":
        return (extract_field if approach == "final" else baseline_field)(field, pages)
    if approach == "final":
        return extract_invoice_number_v10_1(pages)
    value, page = extract_invoice_number_v9(pages)
    if value is None:
        return None
    # V9 returns no box: locate the OCR box containing its value
    p = next(p for p in pages if p["page"] == page)
    for text, score, box in zip(p["texts"], p["scores"], p["boxes"]):
        if value in text:
            xs, ys = [q[0] for q in box], [q[1] for q in box]
            return dict(value=value, page=page, conf=float(score),
                        rect=(min(xs), min(ys), max(xs), max(ys)))
    return dict(value=value, page=page, conf=0.0, rect=None)

def occurrences(field, pages, best):
    """Every place where the selected value appears as a candidate."""
    if field == "invoice_number":
        found = [c for c in candidates_with_features(pages) if rule_score(c["features"]) >= 1.0]
    else:
        found = candidates(field, pages)
    key, out, seen = normalize(field, best["value"]), [best], [(best["page"], best["rect"])]
    for c in found:
        if normalize(field, c["value"]) != key:
            continue
        cy = (c["rect"][1] + c["rect"][3]) / 2
        if not any(p == c["page"] and r[1] <= cy <= r[3] and min(r[2], c["rect"][2]) > max(r[0], c["rect"][0])
                   for p, r in seen):
            out.append(c)
            seen.append((c["page"], c["rect"]))
    return out

def run(ocr_rows, ids, approach):
    by_id = {r["document_id"]: r for r in ocr_rows}
    records, proposals, errors = [], [], []
    for d in ids:
        fields = dict.fromkeys(FIELDS)
        try:
            if d not in by_id or "error" in by_id[d]:
                raise RuntimeError(by_id.get(d, {}).get("error", "no OCR record"))
            pages = by_id[d]["pages"]
            sizes = {p["page"]: (p.get("width"), p.get("height")) for p in pages}
            for field in FIELDS:
                best = predict(field, pages, approach)
                if not best:
                    continue
                fields[field] = normalize(field, best["value"])
                occ = occurrences(field, pages, best) if approach == "final" else [best]
                for k, c in enumerate(occ):
                    if c["rect"] is None:
                        continue
                    w, h = sizes[c["page"]]
                    proposals.append(dict(
                        proposal_id=f"{d}:{field}:{k}", document_id=d, field=field,
                        value=normalize(field, c["value"]), raw_value=c["value"], page=c["page"],
                        box=[round(float(v), 1) for v in c["rect"]], page_width=w, page_height=h,
                        confidence=round(float(c["conf"]), 4), selected=k == 0, version=VERSION[approach]))
        except Exception as e:
            errors.append({"id": d, "error": repr(e)})
        records.append({"id": d, "filename": f"{d}.pdf", "fileurl": SOURCE + d, "fields": fields})
    return records, proposals, errors

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "test"], required=True)
    ap.add_argument("--ocr", required=True)
    ap.add_argument("--approach", choices=["final", "baseline"], default="final")
    a = ap.parse_args()
    records, proposals, errors = run(read_jsonl(a.ocr), split_ids(a.split), a.approach)
    # OCR files from the first notebook lack page sizes; fill from 200 DPI PDFs if needed
    out = f"outputs/{a.split}/{a.approach}"
    write_jsonl(f"{out}/extractions.jsonl", records)
    write_jsonl(f"{out}/proposals.jsonl", proposals)
    write_jsonl(f"{out}/errors.jsonl", errors)
    print(len(records), "records,", len(proposals), "proposals,", len(errors), "errors ->", out)

if __name__ == "__main__":
    main()
