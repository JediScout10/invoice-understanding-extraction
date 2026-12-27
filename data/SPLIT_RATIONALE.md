# Split
200 development / 150 held-out test, random seed 42, fixed before the extraction experiments as handed over.
The script that created it is not available in this repository.

Limitations:
- No duplicate / near-duplicate or vendor grouping pass is on record. Similar templates may appear on both sides,
  which could make test results optimistic. The split is deliberately not changed after experimentation.
- No vendor, layout or scan-quality coverage targets are on record.
- The manifest was not committed to Git before experimentation (no Git history existed).
