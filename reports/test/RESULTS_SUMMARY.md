# Held-out test results

## Evaluation scope

The frozen extraction pipeline was evaluated on 150 held-out documents.
Both baseline and final approaches processed all 150 documents with zero
extraction errors and passed schema validation.

The frozen source commit is:

`4c5fa0b5f0043655f9324629048a4e482a55b4d6`

## Aggregate value metrics

| Metric | Baseline | Final |
|---|---:|---:|
| Micro precision | 0.6210 | 0.7347 |
| Micro recall | 0.6910 | 0.7745 |
| Micro F1 | 0.6542 | 0.7541 |

## Per-field value metrics

| Field | Baseline precision | Baseline recall | Baseline F1 | Final precision | Final recall | Final F1 |
|---|---:|---:|---:|---:|---:|---:|
| invoice_number | 0.6806 | 0.6667 | 0.6735 | 0.8231 | 0.8231 | 0.8231 |
| invoice_date | 0.9023 | 0.8163 | 0.8571 | 0.8913 | 0.8367 | 0.8632 |
| total_amount | 0.4052 | 0.5222 | 0.4563 | 0.5824 | 0.5889 | 0.5856 |
| amount_due | 0.7971 | 0.7857 | 0.7914 | 0.7250 | 0.8286 | 0.7733 |
| purchase_order | 0.1549 | 0.4400 | 0.2292 | 0.3265 | 0.6400 | 0.4324 |

## Per-field extraction counts

### Baseline

| Field | Annotated | Predicted | Correct | Incorrect | Missed | Spurious |
|---|---:|---:|---:|---:|---:|---:|
| invoice_number | 147 | 144 | 98 | 43 | 6 | 3 |
| invoice_date | 147 | 133 | 120 | 10 | 17 | 3 |
| total_amount | 90 | 116 | 47 | 21 | 22 | 48 |
| amount_due | 70 | 69 | 55 | 8 | 7 | 6 |
| purchase_order | 25 | 71 | 11 | 10 | 4 | 50 |

### Final

| Field | Annotated | Predicted | Correct | Incorrect | Missed | Spurious |
|---|---:|---:|---:|---:|---:|---:|
| invoice_number | 147 | 147 | 121 | 23 | 3 | 3 |
| invoice_date | 147 | 138 | 123 | 12 | 12 | 3 |
| total_amount | 90 | 91 | 53 | 11 | 26 | 27 |
| amount_due | 70 | 80 | 58 | 6 | 6 | 16 |
| purchase_order | 25 | 49 | 16 | 5 | 4 | 28 |

## Joint value, page and bounding-box metrics

A joint match requires a correct normalized value, a correct page, and
bounding-box IoU of at least 0.50.

| Metric | Baseline | Final |
|---|---:|---:|
| Micro precision | 0.5009 | 0.6574 |
| Micro recall | 0.5574 | 0.6931 |
| Micro F1 | 0.5277 | 0.6748 |

### Per-field joint metrics

| Field | Baseline precision | Baseline recall | Baseline F1 | Final precision | Final recall | Final F1 |
|---|---:|---:|---:|---:|---:|---:|
| invoice_number | 0.4444 | 0.4354 | 0.4399 | 0.7347 | 0.7347 | 0.7347 |
| invoice_date | 0.8647 | 0.7823 | 0.8214 | 0.8188 | 0.7687 | 0.7930 |
| total_amount | 0.2328 | 0.3000 | 0.2621 | 0.4835 | 0.4889 | 0.4862 |
| amount_due | 0.7246 | 0.7143 | 0.7194 | 0.6375 | 0.7286 | 0.6800 |
| purchase_order | 0.1549 | 0.4400 | 0.2292 | 0.3265 | 0.6400 | 0.4324 |

## Interpretation

The final approach improved aggregate value F1 from 0.6542 to 0.7541
and aggregate joint value/page/box F1 from 0.5277 to 0.6748.

Value F1 improved for invoice_number, invoice_date, total_amount and
purchase_order. The amount_due value F1 decreased from 0.7914 to 0.7733.

Purchase-order extraction remains the weakest field by final value F1
(0.4324). Total-amount extraction also remains a weaker area (0.5856).

## Evaluation limitations

- Reference annotations do not contain page numbers. The evaluator
  assumes reference page 1 for joint matching. The joint score therefore
  does not independently verify true page correctness.
- Bounding-box matching uses the evaluator's IoU threshold of 0.50.
- OCR of the 150 test documents took 19.3 minutes on CPU (sum of per-document times). Extraction time was not recorded. No GPU was used.
- Vendor/layout breakdowns were not attempted.
- The held-out evaluation reflects the frozen pipeline; no post-test
  tuning was applied.

## Reproducibility and artifacts

Machine-readable baseline and final metrics are available at:

- `reports/test/baseline_metrics.json`
- `reports/test/final_metrics.json`

Per-document disagreement reports:

- `reports/test/baseline_disagreements.csv`
- `reports/test/final_disagreements.csv`

## Reproducibility identifiers

- Frozen commit: `4c5fa0b5f0043655f9324629048a4e482a55b4d6`. The metrics files record `97d86bb2b54cec73d3e72c54544ce906fdc4bf29`, from before the Git history rewrite.
- Split manifest SHA-256: `53c60d466496bf58fc8370675b6eaab52c7106cce4c14c50fcdd17ee9a8f89ea`
- Baseline predictions SHA-256: `c1433b4ca6d9d35e23619009968bffd2eeb68717b0454e017522286c8864768a`
- Final predictions SHA-256: `08e1b9538b284fc43d4c03770cefd317af47f3c419b755567a000ea483b22c06`