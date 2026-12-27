import json

def load_ocr(path):
    with open(path) as f:
        return {r["document_id"]: r["pages"] for r in map(json.loads, f)}
