# Invoice-number extraction: V9 baseline and V10 (development set only)

    python predict.py  <dev_ocr_results.jsonl>
    python evaluate.py <dev_annotation_dir>                       # also writes logs/experiments.jsonl
    python train_lr.py <dev_ocr_results.jsonl> <dev_annotation_dir>  # grouped-CV experiment

Needs numpy and scikit-learn (tested with 2.5.4 and 1.9.1).

- src/v9.py, src/normalize.py: copied verbatim from the notebook (cells 90, 70)
- src/v10.py: candidates, features, hand-set weights, abstain threshold 2.0
- outputs/v9, outputs/v10, outputs/v10_lr: predictions and metrics per version
- outputs/v10/candidates.jsonl: every candidate with raw text, box, page, confidence, corrections
- outputs/v10/remaining_failures.csv

## Caveats
- V10 rules and weights were designed after studying V9 errors on these 190 documents,
  so its dev score is optimistic. It is not a test estimate.
- Run 1 scored 170; one bug fix (run 2) scored 172. Weights and threshold were not retuned.
- The LR ranker's folds are held out from fitting, but its features share the same design bias.
- V10 returns a value on 9 of 10 documents without an annotated number (V9: 6).
- Threshold sweep on V10 (correct / spurious): 2.0 172/9, 2.6 170/3, 3.0 169/3, 4.0 166/2.

## V10.1 and validation
    python predict_v10_1.py <dev_ocr_results.jsonl>
    python validate.py <dev_ocr_results.jsonl> <dev_annotation_dir>
V10 ranking unchanged; threshold 2.6; value box estimated by character position.
Text F1 0.8995; value+box (IoU>=0.50) F1 0.8254, 156/190 correct.
Page correctness is NOT verified (annotations carry no page). Failure classes are provisional:
the page images have not been inspected.
