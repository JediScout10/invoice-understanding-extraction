# Held-out Test Evaluation

## Evaluation setup

- Dataset split: 150 held-out test documents.
- Baseline and final predictions were generated after the extraction pipeline was frozen.
- Both approaches were evaluated against the same test annotations.
- Metrics are aggregate; document-level predictions and disagreement records are not included here.

## Overall results

| Metric | Baseline | Final |
|---|---:|---:|
| Value precision | 0.6210 | 0.7347 |
| Value recall | 0.6910 | 0.7745 |
| Value F1 | 0.6542 | 0.7541 |
| Value + page + box F1 | 0.5277 | 0.6748 |

## Field-level value F1

| Field | Baseline F1 | Final F1 | Change |
|---|---:|---:|---:|
| invoice_number | 0.6735 | 0.8231 | +0.1496 |
| invoice_date | 0.8571 | 0.8632 | +0.0061 |
| total_amount | 0.4563 | 0.5856 | +0.1293 |
| amount_due | 0.7914 | 0.7733 | -0.0181 |
| purchase_order | 0.2292 | 0.4324 | +0.2032 |

## Interpretation

- Overall value F1 increased from 0.6542 to 0.7541.
- Combined value/page/box F1 increased from 0.5277 to 0.6748.
- The final approach improved invoice number, invoice date, total amount and purchase order value F1.
- Amount due regressed; its value F1 decreased from 0.7914 to 0.7733.
- Purchase order and total amount remain comparatively difficult fields.

## Evaluation limitations

- The annotation data does not provide page numbers. The evaluator assumes page 1, so the combined metric does not independently establish true page correctness.
- The split has no documented duplicate or vendor grouping pass. Similar invoice layouts may occur in both development and test sets.
- Results apply to this dataset and split; they do not establish performance on other invoice collections.

## Reproducibility identifiers

- Frozen extraction commit: `4c5fa0b5f0043655f9324629048a4e482a55b4d6` (the metrics files record `97d86bb2b54cec73d3e72c54544ce906fdc4bf29`, the hash before Git history was rewritten to remove invoice-bearing files)
- Split manifest SHA-256: `53c60d466496bf58fc8370675b6eaab52c7106cce4c14c50fcdd17ee9a8f89ea`
- Baseline predictions SHA-256: `c1433b4ca6d9d35e23619009968bffd2eeb68717b0454e017522286c8864768a`
- Final predictions SHA-256: `08e1b9538b284fc43d4c03770cefd317af47f3c419b755567a000ea483b22c06`

## Error counts (final approach, test)

| Field | Annotated | Predicted | Correct | Wrong value | Missed | Predicted but not annotated |
|---|---:|---:|---:|---:|---:|---:|
| invoice_number | 147 | 147 | 121 | 23 | 3 | 3 |
| invoice_date | 147 | 138 | 123 | 12 | 12 | 3 |
| total_amount | 90 | 91 | 53 | 11 | 26 | 27 |
| amount_due | 70 | 80 | 58 | 6 | 6 | 16 |
| purchase_order | 25 | 49 | 16 | 5 | 4 | 28 |
