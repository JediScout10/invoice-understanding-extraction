# Copied verbatim from notebook cell 90 (V9). Do not edit.

import re
import numpy as np

# V9: label-aware, position-aware invoice number extraction

def extract_invoice_number_v9(pages):

    label_words = re.compile(
        r"\b(?:INVOICE|INVO[IY]CE|INV)\b",
        re.IGNORECASE
    )

    number_words = re.compile(
        r"\b(?:NUMBER|NUHBER|NO\.?|#)\b",
        re.IGNORECASE
    )

    def clean_value(text):
        text = text.strip()
        text = re.sub(r"^[\s:.,;]+", "", text)
        text = re.sub(r"[\s:;,]+$", "", text)
        text = re.sub(r"^[.]+", "", text)
        return text.strip()

    def valid_candidate(text):
        text = clean_value(text)

        if not text or len(text) > 35:
            return False

        if re.search(r"\b(?:DATE|PAYMENT|DUE|PAGE|TOTAL)\b",
                     text, re.IGNORECASE):
            return False

        if re.fullmatch(
            r"[\dA-Za-z#./-]+(?:\s+[\dA-Za-z#./-]+)*",
            text
        ):
            return bool(re.search(r"\d", text))

        return False

    for page in pages:
        items = []

        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            items.append({
                "text": text.strip(),
                "x": float(np.mean(xs)),
                "y": float(np.mean(ys))
            })

        # Step 1: extract values embedded in the label region
        for item in items:
            text = item["text"]

            if re.search(r"\b(?:DATE|DUE)\b", text, re.I):
                continue

            match = re.search(
                r"(?:INVOICE|INVO[IY]CE|INV\.?)"
                r"\s*(?:NUMBER|NUHBER|NO\.?|#)?"
                r"\s*[:#]?\s*"
                r"([A-Z0-9#][A-Z0-9#./ -]*\d[A-Z0-9#./ -]*)",
                text,
                re.I
            )

            if match:
                value = clean_value(match.group(1))
                if valid_candidate(value):
                    return value, page["page"]

        # Step 2: find invoice label regions
        labels = []

        for item in items:
            text = item["text"]

            if re.search(r"\b(?:DATE|DUE)\b", text, re.I):
                continue

            if label_words.search(text):
                labels.append(item)

            elif number_words.search(text):
                labels.append(item)

        # Step 3: locate the nearest plausible value
        for label in labels:
            candidates = []

            for item in items:
                if item is label:
                    continue

                if not valid_candidate(item["text"]):
                    continue

                dx = item["x"] - label["x"]
                dy = item["y"] - label["y"]

                # Same line, to the right
                if 0 < dx < 600 and abs(dy) < 25:
                    score = abs(dy) + dx * 0.01
                    candidates.append((score, item))

                # Directly below the label
                elif 0 < dy < 100 and abs(dx) < 180:
                    score = dy + abs(dx) * 0.05 + 10
                    candidates.append((score, item))

            if candidates:
                candidates.sort(key=lambda x: x[0])
                return clean_value(candidates[0][1]["text"]), page["page"]

    return None, None
