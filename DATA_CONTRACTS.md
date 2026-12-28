# Data contracts
Validate: `uv run python -m invoice.validate --split dev --approach final`

- **Extraction record** ([schema](schemas/extraction.schema.json)): one line per PDF: id, filename, fileurl, fields.
  Every chosen field present; string or null. Real examples are generated at `outputs/dev/final/extractions.jsonl`; they are not published because they contain invoice values.
  `fileurl` follows the Industry Documents Library pattern seen in page footers; links are not individually checked.
- **Proposal** ([schema](schemas/proposal.schema.json)): pages numbered from 1; box `[x1,y1,x2,y2]` in pixels of the
  200 DPI page image. `selected` marks the one behind the record; other occurrences of the same value are kept.
  `confidence` is the OCR text score, **not** a calibrated probability.
- **Label Studio:** x, y, width, height as percentages of page width/height; value in a per-region TextArea.
- **Change record** ([schema](schemas/change_record.schema.json)): accepted / rejected / corrected / added,
  with before and after. Produced only from a real reviewed export.

## Normalization
- invoice_number: upper case, spaces removed.
- invoice_date: ISO `YYYY-MM-DD`; month/day order unless the first number exceeds 12; two-digit years above 30 are 19xx.
- amounts: digits with two decimals, no currency symbol or separators.
- purchase_order: upper case, spaces and edge punctuation removed.

## Document-level value
Highest-ranked candidate across all pages; later pages are slightly penalised. Below a per-field threshold: null.

## Scoring
Exact match after normalization; one reference per field per document. A prediction with no annotation counts as a
false positive (absent and unlabelled cannot be told apart). Joint score also needs the right page and IoU >= 0.50.
**Annotations have no page number; page 1 is assumed.**
Box positions for part of an OCR line are estimated from character positions.
