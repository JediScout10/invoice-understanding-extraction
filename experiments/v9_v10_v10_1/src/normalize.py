# Copied verbatim from notebook cell 70
import re

def normalize_invoice_number(value):
    if value is None:
        return ""

    value = value.upper().strip()

    # Remove spaces around separators
    value = re.sub(r"\s*([-/])\s*", r"\1", value)

    # Remove spaces inside alphanumeric invoice numbers
    value = re.sub(r"\s+", "", value)

    return value
