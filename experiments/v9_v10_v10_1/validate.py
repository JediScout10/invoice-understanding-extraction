"""Text metrics, joint value+box metrics (IoU>=0.50), thresholds, changes, failures."""
import csv, json, sys
sys.path.insert(0, "src")
from normalize import normalize_invoice_number as N
ocr_path, ann = sys.argv[1], sys.argv[2]
rows = lambda p: {r["id"]: r for r in map(json.loads, open(p))}
P = {v: rows(f"outputs/{v}/predictions.jsonl") for v in ("v9", "v10", "v10_1")}
gt = {d: [(f["value"]["tag"], f["value"]["bbox"]) for f in json.load(open(f"{ann}/{d}.json"))["Fields"]
          if f["value"]["label"] == "Invoice_number"] for d in P["v10"]}
docs = [d for d in gt if gt[d]]
def iou(r, b):
    g = (b["xmin"], b["ymin"], b["xmax"], b["ymax"])
    i = max(0, min(r[2], g[2]) - max(r[0], g[0])) * max(0, min(r[3], g[3]) - max(r[1], g[1]))
    area = lambda a: (a[2] - a[0]) * (a[3] - a[1])
    return i / (area(r) + area(g) - i) if i else 0
text_ok = lambda p, d: p["invoice_number"] is not None and N(p["invoice_number"]) == N(gt[d][0][0])
box_ok = lambda p, d: text_ok(p, d) and iou(p["rect"], gt[d][0][1]) >= 0.5
def score(pred, ok, t=None):
    emit = [d for d in gt if pred[d]["invoice_number"] is not None and (t is None or pred[d]["rank_score"] >= t)]
    tp = sum(ok(pred[d], d) for d in emit if gt[d])
    missed = sum(d not in emit for d in docs)
    spur = sum(not gt[d] for d in emit)
    p, r = tp / len(emit), tp / len(docs)
    return dict(correct=tp, incorrect=len(docs) - missed - tp, missed=missed, spurious=spur,
                P=round(p, 4), R=round(r, 4), F1=round(2 * p * r / (p + r), 4))
out = {}
print("TEXT")
for v in P: out[v] = {"text": score(P[v], text_ok)}; print(v, out[v]["text"])
print("VALUE+BOX")
for v in ("v10", "v10_1"): out[v]["value_box"] = score(P[v], box_ok); print(v, out[v]["value_box"])
print("THRESHOLDS (V10 ranking; text | V10.1 boxes)")
for t in (2.0, 2.6):
    print(t, score(P["v10"], text_ok, t))
for a, b, ok in (("v9","v10_1",text_ok), ("v10","v10_1",text_ok), ("v10","v10_1",box_ok)):
    fx = [d for d in docs if ok(P[b][d], d) and not ok(P[a][d], d)]
    br = [d for d in docs if ok(P[a][d], d) and not ok(P[b][d], d)]
    k = f"{a}->{b} {'text' if ok is text_ok else 'box'}"
    out[k] = dict(fixed=fx, broken=br); print(k, len(fx), "fixed,", len(br), "broken", br if len(br) < 12 else "")
boxfail = [d for d in docs if text_ok(P["v10_1"][d], d) and not box_ok(P["v10_1"][d], d)]
print("right text, IoU<0.5:", [(d, round(iou(P["v10_1"][d]["rect"], gt[d][0][1]), 2), P["v10_1"][d]["page"], P["v10_1"][d]["source"]) for d in boxfail])
mp = [d for d, pages in ((r["document_id"], r["pages"]) for r in map(json.loads, open(ocr_path))) if len(pages) > 1]
print("multipage docs", len(mp), "| predictions beyond page 1:", [(d, P["v10_1"][d]["page"], box_ok(P["v10_1"][d], d) if gt[d] else None) for d in P["v10_1"] if P["v10_1"][d].get("page", 1) > 1])
out["box_failures"] = boxfail
json.dump(out, open("outputs/v10_1/metrics.json", "w"), indent=1)

# failure table: class is derived from whether the correct text was ever generated
from ocr_io import load_ocr
from v10 import extract_invoice_number_v10
ocr = load_ocr(ocr_path)
with open("outputs/v10_1/failures.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(["id", "expected", "v10_predicted", "v10_1_predicted", "provisional_class", "rank_of_correct", "visually_checked"])
    for d in docs:
        if text_ok(P["v10_1"][d], d): continue
        c = extract_invoice_number_v10(ocr[d])[1]
        rank = next((i + 1 for i, x in enumerate(c) if N(x["value"]) == N(gt[d][0][0])), None)
        w.writerow([d, gt[d][0][0], P["v10"][d]["invoice_number"], P["v10_1"][d]["invoice_number"],
                    "OCR recognition (correct text never generated)" if rank is None else "candidate ranking / abstention", rank, "no"])
