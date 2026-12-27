"""Shared paths, split loading and OCR IO. Never reads annotations."""
import csv, hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "data/split_manifest.csv"
MANIFEST_SHA256 = "53c60d466496bf58fc8370675b6eaab52c7106cce4c14c50fcdd17ee9a8f89ea"
FIELDS = ["invoice_number", "invoice_date", "total_amount", "amount_due", "purchase_order"]
ANNOTATION_LABEL = {"invoice_number": "Invoice_number", "invoice_date": "Invoice_date",
                    "total_amount": "total_amount", "amount_due": "amount_due",
                    "purchase_order": "Purchase_order"}

def split_ids(split):
    """split: 'dev' or 'test'. Verifies the frozen manifest every time."""
    data = MANIFEST.read_bytes()
    assert hashlib.sha256(data).hexdigest() == MANIFEST_SHA256, "split manifest changed"
    rows = list(csv.DictReader(data.decode().splitlines()))
    dev = [r["document_id"] for r in rows if r["split"] == "development"]
    test = [r["document_id"] for r in rows if r["split"] == "held_out_test"]
    assert len(dev) == 200 and len(test) == 150 and len(set(dev + test)) == 350
    return sorted(dev if split == "dev" else test)

def read_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]

def write_jsonl(path, rows):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
