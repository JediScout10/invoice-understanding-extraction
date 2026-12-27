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

## Review and evidence status

Label Studio configuration and development task generation exist in `artifacts/label_studio/`. Human review,
a reviewed export, and a change log are not complete. Genuine agent trace exports and the demo recording are
missing; see `agent_traces/README.md` and `evidence/DEMO.md`.

## Held-out test status

Held-out evaluation has not been performed. There is no Git commit or frozen tag yet. Do not evaluate the test
annotations until the solution is frozen and test predictions have been saved. The split is unchanged; see
`data/SPLIT_RATIONALE.md` for the missing duplicate/vendor grouping and other limitations.
