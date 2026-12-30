# Process log

Do not infer missing dates, hours, or results.

## Work before 28 Dec 2026

Reconstructed from project files; exact dates are not confirmed.

- The local `data/split_manifest.csv` records the frozen seed-42 split: 200 development and 150 held-out documents. The split-creation script is unavailable, limiting independent reproduction of the exact split.
- Tried PaddleOCR, then moved to RapidOCR. The original development OCR run covered 200 documents and 334 pages.
- Invoice-number results: V9 129/190, V10 172/190, V10.1 170/190; the logistic-regression ranker scored 164/190.
- Visually checked 44 failure or unannotated cases.
- V10.2 was reported as 175/190, but its code was not delivered; it is unverified and was not used.
- Time spent: not recorded.

## 28 Dec 2026: implementation and initial audit

- Reproduced V9, V10, and V10.1 predictions byte for byte.
- Found that OCR rendering had depended on annotation `image_dims`. The packaged renderer uses 200 DPI: 199/200 first pages matched in size, one differed by 1 pixel, and rendered pixels differed slightly on 261/334 pages.
- On 31 single-page documents, invoice-number predictions were unchanged for all 31; 1,640/1,814 OCR lines were identical.
- `outputs/dev/ocr.jsonl` remains from the original notebook render with page sizes added; it was not produced by the packaged OCR command.
- Added rules for invoice date, total amount, amount due, and purchase order; added baseline extraction, scoring, schemas, validation, and Label Studio conversion.
- The first total rules produced many predictions on documents without a total. Final `amount_due` development value F1 was below baseline.
- A small model and vendor/layout breakdown were not attempted.

## 28 Dec 2026: follow-up packaged OCR and audit-only evaluation

- Ran the packaged OCR command on the development split into `outputs/dev/ocr_audit.jsonl`, leaving `outputs/dev/ocr.jsonl` untouched. The command completed for all 200 development PDFs and 334 pages with zero OCR failures. Two invocations stopped with `OSError [Errno 22]` while writing at 160 and 199 processed documents; resuming completed the remaining work.
- Compared the audit OCR with the prior artifact: page counts and dimensions matched; OCR text entries were 25,448 versus 25,389, with 3,799 text-string, 10,645 confidence-score, and 5,745 bounding-box differences.
- Generated baseline and final predictions from the audit OCR into `outputs/dev/audit/{baseline,final}/` using a temporary script calling the extraction function directly. Each has 200 records and zero extraction errors; the baseline has 675 proposals and final has 1,137. Both prediction sets passed the existing schemas.
- Evaluated only against development annotations in a local folder outside the repository. Latest audit-only micro value F1: baseline 0.6286, final 0.7727. Latest audit-only micro value+page+box F1: baseline 0.4992, final 0.6985. Audit reports are in `reports/dev/audit/`; historical reports in `reports/dev/` were preserved.
- The evaluator assumes reference page 1 because annotations have no page number. Combined scores do not establish true page correctness.
- Audited all three OCR model files and recorded their sizes, hashes, tensor-element counts, and licensing evidence in `artifacts/models.json`. The total is 7,854,927 stored ONNX tensor elements, not a verified trainable-parameter count. The legacy classifier's Apache-2.0 evidence relies on RapidOCR's installed model-specific license notice; a separate upstream classifier-specific model card was not located.

## Remaining work and limitations

- Human review was completed for 12 Label Studio tasks covering 11 unique development documents. The latest reviewed export and generated change log are preserved locally and excluded from Git because the export contains embedded invoice images.
- The change log records 46 actions: 34 accepted, 2 rejected, 3 corrected, and 7 added. Task 10 (`ppfj0064`) was rechecked; both `B229572` regions are labelled `invoice_number` and accepted.
- Genuine agent trace exports are missing. The demo recording is missing.
- The extraction pipeline was frozen at annotated tag `frozen`, now pointing to commit `4c5fa0b5f0043655f9324629048a4e482a55b4d6` (the metrics files record `97d86bb2b54cec73d3e72c54544ce906fdc4bf29`, the hash before Git history was rewritten to remove invoice-bearing files).
- The held-out test was evaluated after the freeze. See the 28 Dec 2026 held-out evaluation section below.
- The split has not been changed. As documented in `data/SPLIT_RATIONALE.md`, duplicate/near-duplicate and vendor grouping were not performed, and vendor/layout/scan-quality coverage targets are not documented. The split-creation script is unavailable.
- Freeze time and time spent are not recorded.

## 28 Dec 2026: dataset license review

- Inspected the original dataset `README.md` and `LICENSE.txt` only; no annotation contents were accessed.
- The dataset is licensed under CC BY-NC 4.0. The license permits sharing licensed material and adaptations for noncommercial purposes subject to attribution and other conditions.
- The license does not specifically clarify whether a derived manifest containing document IDs and split assignments may be published. Permission to publish `data/split_manifest.csv` is unconfirmed; this review makes no claim of legal permission or prohibition.
- The underlying documents have rights separate from the dataset license. Keep `data/split_manifest.csv` out of Git and do not stage or commit it while publication permission is unconfirmed.

## 28 Dec 2026: frozen held-out evaluation

- Created annotated Git tag `frozen` before held-out evaluation; it now points to `4c5fa0b5f0043655f9324629048a4e482a55b4d6` (the metrics files record `97d86bb2b54cec73d3e72c54544ce906fdc4bf29`, the hash before Git history was rewritten to remove invoice-bearing files).
- Ran packaged OCR on all 150 held-out documents. The output contains 150 records and is stored locally at `outputs/test/ocr.jsonl`.
- Generated baseline and final extraction predictions: 150 records each, 533 baseline proposals and 801 final proposals, zero extraction errors. Both passed schema validation.
- Evaluated both approaches against the held-out annotations.
- Baseline micro value F1: 0.6542. Final micro value F1: 0.7541.
- Baseline value+page+box F1: 0.5277. Final value+page+box F1: 0.6748.
- Final value F1 by field: invoice_number 0.8231; invoice_date 0.8632; total_amount 0.5856; amount_due 0.7733; purchase_order 0.4324.
- `amount_due` was the only field whose value F1 decreased relative to baseline.
- Test predictions remain local under `outputs/test/` and are excluded from Git. Aggregate baseline/final metrics and `RESULTS_SUMMARY.md` are committed under `reports/test/`; document-level disagreement CSVs remain untracked. The frozen source was not modified after evaluation.
- The evaluator assumes reference page 1 because annotations do not contain page numbers; combined metrics do not independently establish true page correctness.
- Genuine agent trace exports and the demo recording remain outstanding.

## 28 Dec 2026: publication cleanup and clean-clone check

- Removed an image-bearing Label Studio export and an invoice screenshot from Git history. A private backup of the old history is kept outside the repository.
- A fresh clone installed with `uv sync --frozen` and all four module help commands ran. Data-dependent commands cannot run there because the split manifest is not published.

## Later status update (supersedes "remaining" and "excluded" notes above)

- The demo has been recorded. The link and outline are in `evidence/DEMO.md`.
- Commit `3b32e1f` added the split manifest, development and test predictions, disagreement reports and Label Studio review files to the public repository. Earlier entries saying these were excluded describe the state at that time.
- A sanitized trace of a read-only Antigravity audit is in `agent_traces/`. It does not cover implementation and omits prompts, responses, command arguments and tool results. Other session traces are not included.
- The private Git-history backup mentioned above was not found in a search of Downloads. Equivalence of the old and rewritten frozen code has not been independently checked.
- OCR of the 150 test documents took 19.3 minutes on CPU (sum of per-document times).