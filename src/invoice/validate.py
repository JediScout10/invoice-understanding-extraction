"""Validate saved records and proposals against the JSON Schemas and the split."""
import argparse, json
from jsonschema import Draft202012Validator
from .common import ROOT, split_ids, read_jsonl

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "test"], required=True)
    ap.add_argument("--approach", choices=["final", "baseline"], default="final")
    a = ap.parse_args()
    out = ROOT / f"outputs/{a.split}/{a.approach}"
    ids, problems = split_ids(a.split), []
    for name, schema in (("extractions", "extraction"), ("proposals", "proposal")):
        v = Draft202012Validator(json.loads((ROOT / f"schemas/{schema}.schema.json").read_text()))
        rows = read_jsonl(out / f"{name}.jsonl")
        for n, row in enumerate(rows, 1):
            problems += [f"{name} line {n}: {e.message}" for e in v.iter_errors(row)]
        if name == "extractions" and sorted(r["id"] for r in rows) != ids:
            problems.append("document ids do not match the split")
        if name == "proposals":
            if len({r["proposal_id"] for r in rows}) != len(rows):
                problems.append("duplicate proposal_id")
            if any(r["document_id"] not in ids for r in rows):
                problems.append("proposal outside the split")
        print(name, len(rows), "rows checked")
    print("\n".join(problems[:20]) or "VALID")
    raise SystemExit(bool(problems))

if __name__ == "__main__":
    main()
