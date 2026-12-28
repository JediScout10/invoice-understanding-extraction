# Invoice understanding and extraction (INV-CDIP)

Offline, rule-based extraction over RapidOCR output for `invoice_number`, `invoice_date`, `total_amount`,
`amount_due` and `purchase_order` ([why these five](artifacts/chosen_fields.json)). No paid APIs.

## Deliverables

| Item | Location |
|---|---|
| Source | `src/invoice/` |
| Explorations (percent-format) | `notebooks/` |
| Earlier experiments (V9, V10, V10.1) | `experiments/` |
| Schemas and data contracts | `schemas/`, [DATA_CONTRACTS.md](DATA_CONTRACTS.md) |
| Split rationale | [data/SPLIT_RATIONALE.md](data/SPLIT_RATIONALE.md) |
| Development and test metrics | `reports/dev/`, [reports/test/RESULTS_SUMMARY.md](reports/test/RESULTS_SUMMARY.md) |
| Model record | [artifacts/models.json](artifacts/models.json) |
| Label Studio config | [artifacts/label_studio/config.xml](artifacts/label_studio/config.xml) |
| Work log | [PROCESS.md](PROCESS.md) |
| AI traces and demo status | [agent_traces/README.md](agent_traces/README.md), [evidence/DEMO.md](evidence/DEMO.md) |

**Not published:** split manifest, PDFs, annotations, per-document predictions and disagreements, Label Studio
exports, change log and screenshots. They contain invoice data, or permission to publish them is unconfirmed.

## Setup

    uv sync --locked

Python 3.12, CPU only (ONNX Runtime); no GPU is used. Obtain the dataset separately and put the PDFs in `data/pdfs/`.
Every data command also needs `data/split_manifest.csv` (SHA-256
`53c60d466496bf58fc8370675b6eaab52c7106cce4c14c50fcdd17ee9a8f89ea`). **A fresh clone cannot run them without it.**

## Development commands

    uv run python -m invoice.ocr --split dev --pdf-dir data/pdfs --out outputs/dev/ocr.jsonl
    uv run python -m invoice.extract --split dev --ocr outputs/dev/ocr.jsonl --approach final
    uv run python -m invoice.validate --split dev --approach final
    uv run python -m invoice.evaluate --split dev --approach final --annotations PATH_TO_ANNOTATIONS

Use `--approach baseline` for the baseline. Outputs go to `outputs/<split>/<approach>/` and reports to
`reports/<split>/`; re-running evaluation overwrites the existing report.

## Test commands

Run only with the code at the `frozen` tag. Save predictions before using test annotations.

    uv run python -m invoice.ocr --split test --pdf-dir data/pdfs --out outputs/test/ocr.jsonl
    uv run python -m invoice.extract --split test --ocr outputs/test/ocr.jsonl --approach baseline
    uv run python -m invoice.extract --split test --ocr outputs/test/ocr.jsonl --approach final
    uv run python -m invoice.evaluate --split test --approach baseline --annotations PATH_TO_ANNOTATIONS
    uv run python -m invoice.evaluate --split test --approach final --annotations PATH_TO_ANNOTATIONS

## Label Studio

Run separately from the project environment:

    uvx --python 3.12 --from "label-studio==1.23.2" --with "numpy==2.2.6" --with "sentry-sdk>=2.16,<3" python -m label_studio.server start

Paste `config.xml` into the labeling interface. Create tasks (the IDs must be development documents), import the
JSON, review, export as JSON, then build the change log:

    uv run python -m invoice.labelstudio tasks --doc-ids ID1,ID2 --pdf-dir data/pdfs
    uv run python -m invoice.labelstudio changes --export PATH_TO_EXPORT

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

