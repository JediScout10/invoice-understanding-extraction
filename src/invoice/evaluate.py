"""Score saved predictions. The only module (with review tooling) that reads annotations."""
import argparse, csv, hashlib, json, subprocess
from pathlib import Path
from .common import FIELDS, ANNOTATION_LABEL, split_ids, read_jsonl, MANIFEST_SHA256
from .normalize_fields import normalize

def iou(a, b):
    i = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return i / (area(a) + area(b) - i) if i else 0.0

def prf(tp, predicted, actual):
    p, r = tp / predicted if predicted else 0, tp / actual if actual else 0
    return dict(precision=round(p, 4), recall=round(r, 4), f1=round(2 * p * r / (p + r), 4) if p + r else 0)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "test"], required=True)
    ap.add_argument("--approach", choices=["final", "baseline"], default="final")
    ap.add_argument("--annotations", required=True)
    a = ap.parse_args()
    if a.split == "test":   # test references may only be read after the freeze
        git = lambda *c: subprocess.run(["git", *c], capture_output=True, text=True, check=True).stdout.strip()
        assert git("tag", "-l", "frozen"), "create the 'frozen' git tag first"
        assert not git("diff", "frozen", "--", "src", "schemas", "data/split_manifest.csv", ":(exclude)src/invoice/labelstudio.py"), "code changed since freeze"
    out = Path(f"outputs/{a.split}/{a.approach}")
    records = {r["id"]: r for r in read_jsonl(out / "extractions.jsonl")}
    selected = {(p["document_id"], p["field"]): p for p in read_jsonl(out / "proposals.jsonl") if p["selected"]}
    ids = split_ids(a.split)
    assert set(records) == set(ids), "predictions do not match the split"
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    result = dict(git_commit=commit, manifest_sha256=MANIFEST_SHA256, split=a.split, approach=a.approach, documents=len(ids),
                  predictions_sha256=hashlib.sha256((out / "extractions.jsonl").read_bytes()).hexdigest(), fields={})
    rows, totals = [], [0, 0, 0, 0]
    for field in FIELDS:
        tp = tp_box = predicted = actual = wrong = missed = spurious = 0
        for d in ids:
            ann = json.loads((Path(a.annotations) / f"{d}.json").read_text())
            gold = [f["value"] for f in ann["Fields"] if f["value"]["label"] == ANNOTATION_LABEL[field]]
            pred = records[d]["fields"][field]
            predicted += pred is not None
            actual += bool(gold)
            if not gold:
                if pred is not None:
                    spurious += 1
                    rows.append([d, field, "", pred, "spurious"])
                continue
            g, b = gold[0], gold[0]["bbox"]
            if pred is None:
                missed += 1
                rows.append([d, field, g["tag"], "", "missed"])
            elif pred != normalize(field, g["tag"]):
                wrong += 1
                rows.append([d, field, g["tag"], pred, "wrong value"])
            else:
                tp += 1
                p = selected.get((d, field))
                # annotations carry no page: the reference page is assumed to be 1
                if p and p["page"] == 1 and iou(p["box"], [b["xmin"], b["ymin"], b["xmax"], b["ymax"]]) >= 0.5:
                    tp_box += 1
                else:
                    rows.append([d, field, g["tag"], pred, "right value, wrong page or box"])
        result["fields"][field] = dict(
            annotated=actual, predicted=predicted, correct=tp, incorrect=wrong, missed=missed,
            spurious=spurious, value=prf(tp, predicted, actual),
            value_page_box=dict(correct=tp_box, **prf(tp_box, predicted, actual)))
        totals = [x + y for x, y in zip(totals, [tp, tp_box, predicted, actual])]
    result["micro"] = dict(value=prf(totals[0], totals[2], totals[3]), value_page_box=prf(totals[1], totals[2], totals[3]))
    rep = Path(f"reports/{a.split}")
    rep.mkdir(parents=True, exist_ok=True)
    (rep / f"{a.approach}_metrics.json").write_text(json.dumps(result, indent=1))
    with open(rep / f"{a.approach}_disagreements.csv", "w") as f:
        w = csv.writer(f)
        w.writerow(["id", "field", "reference", "predicted", "type"])
        w.writerows(rows)
    print(f"{'field':16}{'correct':>9}{'P':>8}{'R':>8}{'F1':>8}{'box F1':>8}")
    for k, v in result["fields"].items():
        s = v["value"]
        print(f"{k:16}{v['correct']:>5}/{v['annotated']:<3}{s['precision']:>8}{s['recall']:>8}{s['f1']:>8}{v['value_page_box']['f1']:>8}")
    print("micro", result["micro"])

if __name__ == "__main__":
    main()
