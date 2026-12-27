"""Experiment: logistic-regression ranker on V10 candidates, grouped 5-fold CV.
Each document is predicted by a model that never saw its group. Groups come from
first-page OCR text similarity (a stand-in for vendor templates), not from labels."""
import json, sys, os
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
sys.path.insert(0, "src")
from ocr_io import load_ocr
from normalize import normalize_invoice_number as N
from v10 import candidates_with_features, WEIGHTS

ocr, ann = load_ocr(sys.argv[1]), sys.argv[2]
docs = list(ocr)
X = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)).fit_transform(
    [" ".join(ocr[d][0]["texts"]) for d in docs])
S = (X @ X.T).toarray()
parent = list(range(len(docs)))
def find(i):
    while parent[i] != i: i = parent[i]
    return i
for i in range(len(docs)):
    for j in range(i):
        if S[i, j] > 0.5: parent[find(i)] = find(j)
groups = np.array([find(i) for i in range(len(docs))])
gt = {d: [N(f["value"]["tag"]) for f in json.load(open(f"{ann}/{d}.json"))["Fields"]
          if f["value"]["label"] == "Invoice_number"] for d in docs}
C = {d: candidates_with_features(ocr[d]) for d in docs}
keys = list(WEIGHTS)
M = {d: np.array([[c["features"][k] for k in keys] for c in C[d]]) for d in docs}

pred = {}
for fold, (tr, te) in enumerate(GroupKFold(5).split(docs, groups=groups)):
    A = np.vstack([M[docs[i]] for i in tr if gt[docs[i]]])
    y = np.array([N(c["value"]) in gt[docs[i]] for i in tr if gt[docs[i]] for c in C[docs[i]]])
    model = LogisticRegression(max_iter=5000, C=1.0).fit(A, y)
    for i in te:
        d = docs[i]
        p = model.predict_proba(M[d])[:, 1]
        k = int(p.argmax())
        pred[d] = (C[d][k]["value"] if p[k] >= 0.1 else None, float(p[k]), fold)
with open("outputs/v10_lr/predictions.jsonl", "w") as f:
    for d in docs:
        f.write(json.dumps(dict(id=d, invoice_number=pred[d][0], prob=pred[d][1], fold=pred[d][2])) + "\n")
ann_docs = [d for d in docs if gt[d]]
right = lambda d: pred[d][0] is not None and N(pred[d][0]) in gt[d]
res = dict(correct=sum(map(right, ann_docs)), total=len(ann_docs),
           missing=sum(pred[d][0] is None for d in ann_docs),
           spurious_on_unannotated=sum(pred[d][0] is not None for d in docs if not gt[d]),
           groups=len(set(groups)), folds=5)
res["incorrect"] = res["total"] - res["correct"] - res["missing"]
json.dump(res, open("outputs/v10_lr/metrics.json", "w"), indent=1)
print(res)
