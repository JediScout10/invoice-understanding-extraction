"""Build Label Studio tasks (one per page) and turn a reviewed export into change records.

  tasks   --doc-ids a,b,c --pdf-dir DIR   images embedded, ready to import (contains scans)
  tasks-all                               every dev page, image referenced by file name
  changes --export export.json
"""
import argparse, base64, json
from pathlib import Path
from .common import ROOT, read_jsonl, write_jsonl, split_ids

OUT = ROOT / "artifacts/label_studio"

def regions(props):
    out = []
    for p in props:
        x1, y1, x2, y2 = p["box"]
        geo = dict(x=100 * x1 / p["page_width"], y=100 * y1 / p["page_height"],
                   width=100 * (x2 - x1) / p["page_width"], height=100 * (y2 - y1) / p["page_height"])
        base = dict(id=p["proposal_id"], to_name="page", original_width=p["page_width"],
                    original_height=p["page_height"])
        out.append(dict(base, from_name="field", type="rectanglelabels",
                        value=dict(geo, rectanglelabels=[p["field"]])))
        out.append(dict(base, from_name="value", type="textarea", value=dict(geo, text=[p["value"] or ""])))
    return out

def build(ids, pdf_dir=None):
    ocr = {r["document_id"]: r for r in read_jsonl(ROOT / "outputs/dev/ocr.jsonl")}
    props = read_jsonl(ROOT / "outputs/dev/final/proposals.jsonl")
    tasks = []
    for d in ids:
        pdf = None
        if pdf_dir:
            import pymupdf
            pdf = pymupdf.open(Path(pdf_dir) / f"{d}.pdf")
        for page in ocr[d]["pages"]:
            n = page["page"]
            image = f"{d}_p{n}.jpg"
            if pdf:
                jpg = pdf[n - 1].get_pixmap(dpi=200).tobytes("jpeg", jpg_quality=80)
                image = "data:image/jpeg;base64," + base64.b64encode(jpg).decode()
            mine = [p for p in props if p["document_id"] == d and p["page"] == n]
            tasks.append(dict(data=dict(image=image, document_id=d, page=n),
                              predictions=[dict(model_version="final-rules-1.0", result=regions(mine))]))
    return tasks

def read_regions(result):
    out = {}
    for r in result:
        v = r["value"]
        e = out.setdefault(r["id"], {})
        if r["type"] == "rectanglelabels":
            w, h = r["original_width"], r["original_height"]
            e["field"] = v["rectanglelabels"][0]
            e["box"] = [round(v["x"] * w / 100, 1), round(v["y"] * h / 100, 1),
                        round((v["x"] + v["width"]) * w / 100, 1), round((v["y"] + v["height"]) * h / 100, 1)]
        elif r["type"] == "textarea":
            e["value"] = (v.get("text") or [""])[0]
    return {k: v for k, v in out.items() if "field" in v}

def changes(export):
    records = []
    for task in json.loads(Path(export).read_text()):
        done = [a for a in task.get("annotations", []) if not a.get("was_cancelled")]
        if not done:
            continue
        d, page = task["data"]["document_id"], task["data"]["page"]
        original = {p["proposal_id"]: p for p in read_jsonl(ROOT / "outputs/dev/final/proposals.jsonl")
                    if p["document_id"] == d and p["page"] == page}
        before = read_regions(regions(original.values()))
        after = read_regions(done[-1]["result"])
        for k in sorted(set(before) | set(after)):
            b, a = before.get(k), after.get(k)
            if b and a:
                same = (b["field"] == a["field"] and b.get("value") == a.get("value")
                        and all(abs(x - y) < 2 for x, y in zip(b["box"], a["box"])))
                action = "accepted" if same else "corrected"
            else:
                action = "rejected" if b else "added"
            side = lambda r: r and {"value": r.get("value"), "box": r["box"]}
            records.append(dict(task_id=task["id"], document_id=d, page=page, field=(a or b)["field"],
                                proposal_id=k if b else None, action=action, before=side(b), after=side(a)))
    return records

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["tasks", "tasks-all", "changes"])
    ap.add_argument("--doc-ids")
    ap.add_argument("--pdf-dir")
    ap.add_argument("--export")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if a.command == "changes":
        rows = changes(a.export)
        write_jsonl(OUT / "change_log.jsonl", rows)
        print({k: sum(r["action"] == k for r in rows) for k in ("accepted", "rejected", "corrected", "added")})
        return
    if a.command == "tasks":
        ids, name = a.doc_ids.split(","), "review_tasks_with_images.json"
        assert set(ids) <= set(split_ids("dev")), "review uses development documents only"
    else:
        ids, name = split_ids("dev"), "tasks_all_dev.json"
    tasks = build(ids, a.pdf_dir if a.command == "tasks" else None)
    (OUT / name).write_text(json.dumps(tasks))
    print(len(tasks), "tasks ->", OUT / name)

if __name__ == "__main__":
    main()
