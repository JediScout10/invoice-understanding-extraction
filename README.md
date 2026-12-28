# Invoice understanding and extraction (INV-CDIP)

Offline, rule-based extraction over RapidOCR output. The five fields are `invoice_number`, `invoice_date`, `total_amount`, `amount_due`, and `purchase_order`.

## Setup

    uv sync --locked

Python 3.12. Put the development PDFs in `data/pdfs/` (ignored by Git). The development annotations are external:
`C:\Users\rohit\Downloads\INV-CDIP-Dataset\annotation`. `data/annotations/` is absent.

## Development commands

Run from the repository root:

    uv run python -m invoice.ocr --split dev --pdf-dir data/pdfs --out outputs/dev/ocr.jsonl
    uv run python -m invoice.extract --split dev --ocr outputs/dev/ocr.jsonl --approach final
    uv run python -m invoice.validate --split dev --approach final
    uv run python -m invoice.evaluate --split dev --approach final --annotations "C:\Users\rohit\Downloads\INV-CDIP-Dataset\annotation"

Use `--approach baseline` for the baseline extraction or evaluation. The extraction CLI writes to
`outputs/<split>/<approach>/`; the evaluation CLI writes to `reports/<split>/` and has no custom output-path
option. Running evaluation again will overwrite that approach's existing reports. Audit-only predictions and
metrics were generated separately under `outputs/dev/audit/` and `reports/dev/audit/`.

## Development results

The original development reports remain preserved under `reports/dev/`. These are historical results:

| Field | Baseline value F1 | Final value F1 | Final value+page+box F1 |
|---|---:|---:|---:|
| invoice_number | .674 | .900 | .825 |
| invoice_date | .818 | .844 | .813 |
| total_amount | .434 | .719 | .555 |
| amount_due | .752 | .675 | .614 |
| purchase_order | .338 | .462 | .392 |
| micro | .630 | .773 | .696 |

The separate latest audit-only reports are under `reports/dev/audit/`:

The packaged OCR audit processed all 200 development PDFs (334 pages) with zero failures.

| Approach | Micro value F1 | Micro value+page+box F1 |
|---|---:|---:|
| Baseline | .6286 | .4992 |
| Final | .7727 | .6985 |

Annotations contain no page number. The evaluator assumes reference page 1 for the combined score; this does
**not** verify true page correctness. Rules were developed using development documents, so development scores
may be optimistic.

## Model and licensing record

The three OCR models contain 7,854,927 stored ONNX tensor elements in total. This is **not** a verified
trainable-parameter count. Per-model sizes, hashes, licensing evidence, and the legacy-classifier qualification
are recorded in `artifacts/models.json`.

## Dataset license and split manifest

The original dataset README and `LICENSE.txt` identify the dataset license as CC BY-NC 4.0. It permits sharing
licensed material and adaptations for noncommercial purposes, subject to attribution and other conditions.
The license does not specifically clarify whether publishing a derived document-ID split manifest is permitted,
so permission to publish `data/split_manifest.csv` is unconfirmed. This is not a claim of legal permission or
prohibition. The underlying documents have rights separate from the dataset license.

The manifest exists locally and records the frozen seed-42 split: 200 development and 150 held-out documents.
The split-creation script is unavailable, limiting independent reproduction of the exact split. Keep
`data/split_manifest.csv` out of Git; do not stage or commit it while publication permission is unconfirmed.

## Review and evidence status

Human review was completed for 12 Label Studio tasks covering 11 unique development documents. The latest reviewed export is preserved locally under `artifacts/label_studio/` and is excluded from Git because it contains embedded invoice images.

The generated change log contains 46 review actions:
- Accepted: 34
- Rejected: 2
- Corrected: 3
- Added: 7

Task 10 (`ppfj0064`) was rechecked. Both `B229572` regions are labelled `invoice_number` and recorded as accepted.

The change log and reviewed export remain local. Genuine agent trace exports and the demo recording are still missing; see `agent_traces/README.md` and `evidence/DEMO.md`.

## Held-out test results

The frozen pipeline at tag `frozen` (commit `4c5fa0b5f0043655f9324629048a4e482a55b4d6`) was evaluated on 150 held-out documents.

| Metric | Baseline | Final |
|---|---:|---:|
| Micro value precision | 0.6210 | 0.7347 |
| Micro value recall | 0.6910 | 0.7745 |
| Micro value F1 | 0.6542 | 0.7541 |
| Value+page+box F1 | 0.5277 | 0.6748 |

| Field | Baseline value F1 | Final value F1 |
|---|---:|---:|
| invoice_number | 0.6735 | 0.8231 |
| invoice_date | 0.8571 | 0.8632 |
| total_amount | 0.4563 | 0.5856 |
| amount_due | 0.7914 | 0.7733 |
| purchase_order | 0.2292 | 0.4324 |

The final approach improved aggregate metrics, but `amount_due` performed slightly worse than baseline. Purchase-order extraction remains a weak area.

Test predictions are stored locally under `outputs/test/` and excluded from Git. Aggregate test metrics and the held-out results summary are committed under `reports/test/`. Document-level disagreement CSVs remain untracked and are not included in the public repository. Both approaches processed 150 documents with zero extraction errors and passed schema validation.

The combined score uses the evaluator's page and bounding-box matching rules. Original annotations contain no page numbers, so reference page 1 is assumed; this does not independently establish true page correctness.

The frozen source was not changed after held-out evaluation.

