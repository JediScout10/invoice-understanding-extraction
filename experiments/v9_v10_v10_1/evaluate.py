"""Score saved predictions. The only code path (with train_lr.py) that reads annotations."""
import csv, json, sys, os
sys.path.insert(0, "src")
from normalize import normalize_invoice_number as N

ann = sys.argv[1]
def rows(p): return {r["id"]: r for r in map(json.loads, open(p))}
v9, v10 = rows("outputs/v9/predictions.jsonl"), rows("outputs/v10/predictions.jsonl")
gt = {d: [f["value"]["tag"] for f in json.load(open(f"{ann}/{d}.json"))["Fields"]
          if f["value"]["label"] == "Invoice_number"] for d in v9}
docs = [d for d in v9 if gt[d]]
ok = lambda pred, d: N(pred) in [N(x) for x in gt[d]]
cands = {r["id"]: r["candidates"] for r in map(json.loads, open("outputs/v10/candidates.jsonl"))}
recall = [d for d in docs if any(ok(c["value"], d) for c in cands[d])]

def metrics(P):
    c = sum(ok(P[d]["invoice_number"], d) for d in docs)
    miss = sum(P[d]["invoice_number"] is None for d in docs)
    spurious = sum(P[d]["invoice_number"] is not None for d in gt if not gt[d])
    emitted = len(docs) - miss + spurious
    pr, rc = c / emitted, c / len(docs)
    return dict(correct=c, incorrect=len(docs) - miss - c, missing=miss, accuracy=round(c / len(docs), 4),
                precision=round(pr, 4), recall=round(rc, 4), f1=round(2 * pr * rc / (pr + rc), 4),
                spurious_on_unannotated=spurious, unannotated_docs=len(gt) - len(docs))

fixed = [d for d in docs if ok(v10[d]["invoice_number"], d) and not ok(v9[d]["invoice_number"], d)]
broken = [d for d in docs if ok(v9[d]["invoice_number"], d) and not ok(v10[d]["invoice_number"], d)]
with open("outputs/v10/remaining_failures.csv", "w") as f:
    w = csv.writer(f); w.writerow(["id", "expected", "predicted", "status", "cause", "source", "box_text_or_raw", "rank_of_correct"])
    causes = {}
    for d in docs:
        p = v10[d]["invoice_number"]
        if ok(p, d): continue
        rank = next((i + 1 for i, c in enumerate(cands[d]) if ok(c["value"], d)), None)
        if rank is None: cause = "correct value never generated (OCR misread/absent or format)"
        elif p is None: cause = "abstained: correct candidate below threshold"
        elif rank <= 3: cause = "near miss: correct candidate ranked 2-3"
        else: cause = "ranking: correct candidate ranked below 3"
        causes[cause] = causes.get(cause, 0) + 1
        w.writerow([d, gt[d][0], p, "missing" if p is None else "incorrect", cause,
                    v10[d].get("source"), v10[d].get("raw"), rank])
out = dict(v9=metrics(v9), v10=metrics(v10), candidate_recall=[len(recall), len(docs)],
           mean_candidates=round(sum(map(len, cands.values())) / len(cands), 1),
           fixed=fixed, broken=broken, causes=causes,
           corrections_in_predictions=[dict(id=d, **x) for d in v10 for x in v10[d].get("corrections", [])])
json.dump(out, open("outputs/v10/metrics.json", "w"), indent=1)
json.dump(out["v9"], open("outputs/v9/metrics.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k not in ("fixed", "broken")}), "\nfixed", len(fixed), "broken", len(broken), broken)
with open("logs/experiments.jsonl", "a") as f:
    f.write(json.dumps(dict(note=os.environ.get("NOTE", ""), v9=out["v9"]["correct"], v10=out["v10"]["correct"],
                            recall=len(recall), fixed=len(fixed), broken=len(broken))) + "\n")
