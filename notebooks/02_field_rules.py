# %% [markdown]
# # Field rules on the 200 development documents
# Run from the repository root after `uv sync --locked`.

# %%
from invoice.common import read_jsonl, FIELDS
from invoice.fields import candidates, extract_field, baseline_field

ocr = {r["document_id"]: r["pages"] for r in read_jsonl("outputs/dev/ocr.jsonl")}

# %% Look at ranked candidates for one document
for field in FIELDS[1:]:
    print(field, [(c["value"], c["score"]) for c in candidates(field, ocr["fflb0108"])[:3]])

# %% [markdown]
# ## What was tried
# | change | total_amount F1 | purchase_order F1 |
# |---|---|---|
# | first rules | 0.655 | 0.446 |
# | "amount due" labels removed from total; reject "B0X" as a PO; PO needs 2 digits | 0.649 | 0.462 |
# | total threshold 0.3 → 0.8 → **1.2** → 1.6 | 0.649, 0.693, **0.719**, 0.684 | unchanged |
#
# Open failures: PO form numbers repeated across a template (25065), "TOTAL GROSS WT"
# read as a total, totals annotated only as amount_due.
