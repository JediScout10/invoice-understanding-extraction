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

**Published:** split manifest, per-document predictions and disagreements, Label Studio exports and change log.
**Not published:** PDFs, annotations and OCR output.

## Setup

    uv sync --locked

Python 3.12, CPU only (ONNX Runtime); no GPU is used. Obtain the dataset separately and put the PDFs in `data/pdfs/`.
Every data command checks `data/split_manifest.csv` (SHA-256
`53c60d466496bf58fc8370675b6eaab52c7106cce4c14c50fcdd17ee9a8f89ea`, Windows line endings, set by `.gitattributes`).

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

The dataset README and `LICENSE.txt` identify CC BY-NC 4.0. The underlying documents have separate rights.
The split-creation script is unavailable; see [data/SPLIT_RATIONALE.md](data/SPLIT_RATIONALE.md).

## Review and evidence status

12 Label Studio tasks, 11 development documents, 46 actions: 34 accepted, 2 rejected, 3 corrected, 7 added.
The export and change log are in `artifacts/label_studio/`. The demo link is in [evidence/DEMO.md](evidence/DEMO.md).
The agent trace covers a read-only audit only; see [agent_traces/README.md](agent_traces/README.md).

## Held-out test results

The frozen pipeline (tag `frozen`, commit `4c5fa0b5f0043655f9324629048a4e482a55b4d6`) ran on 150 documents.
Value F1: baseline 0.6542, final 0.7541. Value+page+box F1: baseline 0.5277, final 0.6748 (page 1 assumed).
`amount_due` declined and purchase order remains weak. Details:
[reports/test/RESULTS_SUMMARY.md](reports/test/RESULTS_SUMMARY.md).

## Re-scoring saved test predictions

The freeze check rejects a manifest committed after the tag, so score from the tag with the files copied in:

    git checkout frozen
    git -c core.autocrlf=true restore --source=main --worktree -- data/split_manifest.csv outputs/test
    uv run python -m invoice.evaluate --split test --approach final --annotations PATH_TO_ANNOTATIONS
