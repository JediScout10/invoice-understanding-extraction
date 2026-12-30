# %% [markdown]
# Original Colab exploration (converted from the notebook; outputs removed, shell lines commented).

# %%
# original cell 0

from google.colab import files

uploaded = files.upload()

print("\n--- Upload Verification ---")

expected_files = {
    "INV-CDIP-DEV-200.zip",
    "split_manifest.csv"
}

uploaded_files = set(uploaded.keys())

for filename, content in uploaded.items():
    print(f"{filename}: {len(content):,} bytes")

missing = expected_files - uploaded_files

if missing:
    print("\nMissing files:")
    for filename in missing:
        print("-", filename)
else:
    print("\nSUCCESS: Both required files uploaded.")


# %%
# original cell 1
from google.colab import files

uploaded_manifest = files.upload()

if "split_manifest.csv" in uploaded_manifest:
    print("SUCCESS: Split manifest uploaded.")
    print("File size:", len(uploaded_manifest["split_manifest.csv"]), "bytes")
else:
    print("ERROR: split_manifest.csv was not uploaded.")

# %%
# original cell 2
import sys
import platform
import os

print("Python version:", sys.version)
print("Platform:", platform.platform())
print("Working directory:", os.getcwd())

# Check GPU availability
# !nvidia-smi

# Check available disk space
# !df -h /content

# Check uploaded files
for filename in [
    "INV-CDIP-DEV-200.zip",
    "split_manifest.csv"
]:
    print(filename, "EXISTS:", os.path.exists(filename))

# %%
# original cell 3
import sys
import os

print("Python:", sys.version)

gpu_available = os.system("nvidia-smi")

if gpu_available == 0:
    print("GPU detected successfully.")
else:
    print("No NVIDIA GPU detected.")

# %%
# original cell 4
# !nvidia-smi

# %%
# original cell 5
# !python -m pip install paddlepaddle-gpu==3.2.2 \
#    -i https://www.paddlepaddle.org.cn/packages/stable/cu126/

# %%
# original cell 6
import paddle

print("PaddlePaddle version:", paddle.__version__)
print("CUDA compiled:", paddle.device.is_compiled_with_cuda())
print("Current device:", paddle.device.get_device())

if paddle.device.is_compiled_with_cuda():
    paddle.set_device("gpu:0")

    test_tensor = paddle.randn([1000, 1000])
    result = paddle.matmul(test_tensor, test_tensor)

    print("\nGPU computation successful!")
    print("Tensor shape:", result.shape)
    print("Tensor device:", result.place)
else:
    print("\nERROR: PaddlePaddle cannot access CUDA.")

# %%
# original cell 7
# !python -m pip install paddleocr==3.8.0

# %%
# original cell 8
import paddle
import paddleocr
import numpy
import cv2
import pymupdf

print("========== VERSION CHECK ==========")

print("PaddlePaddle:", paddle.__version__)
print("PaddleOCR:", paddleocr.__version__)
print("NumPy:", numpy.__version__)
print("OpenCV:", cv2.__version__)
print("PyMuPDF:", pymupdf.__version__)

print("\n========== GPU CHECK ==========")

print("CUDA compiled:", paddle.device.is_compiled_with_cuda())
print("Current device:", paddle.device.get_device())

paddle.set_device("gpu:0")

x = paddle.randn([500, 500])
y = paddle.matmul(x, x)

print("GPU computation:", y.place)

print("\n========== ENVIRONMENT CHECK ==========")

print("All imports successful.")

# %%
# original cell 9
import importlib.metadata as md
import paddle
import numpy

packages = [
    "paddlepaddle-gpu",
    "paddleocr",
    "paddlex",
    "torch",
    "torchvision",
    "nvidia-nccl-cu12",
    "numpy",
    "opencv-contrib-python",
    "PyMuPDF"
]

print("========== INSTALLED PACKAGES ==========")

for package in packages:
    try:
        print(f"{package}: {md.version(package)}")
    except md.PackageNotFoundError:
        print(f"{package}: NOT INSTALLED")

print("\n========== PADDLE STATUS ==========")
print("Version:", paddle.__version__)
print("CUDA:", paddle.device.is_compiled_with_cuda())
print("Device:", paddle.device.get_device())

print("\n========== NUMPY STATUS ==========")
print("Version:", numpy.__version__)

print("\n========== PYTORCH IMPORT TEST ==========")

try:
    import torch
    print("PyTorch:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())
except Exception as e:
    print(type(e).__name__, str(e))

# %%
# original cell 10
import os
import importlib.metadata as md

print("PaddlePaddle:", md.version("paddlepaddle-gpu"))
print("PaddleOCR:", md.version("paddleocr"))
print("NumPy metadata:", md.version("numpy"))

print("\nUploaded files:")
for f in ["INV-CDIP-DEV-200.zip", "split_manifest.csv"]:
    print(f, os.path.exists("/content/" + f))

# %%
# original cell 11
from google.colab import files

uploaded = files.upload()

required = {
    "INV-CDIP-DEV-200.zip",
    "split_manifest.csv"
}

missing = required - set(uploaded.keys())

if missing:
    print("Missing files:", missing)
else:
    print("\nBoth files uploaded successfully.")

for filename, content in uploaded.items():
    print(filename, "-", len(content), "bytes")

# %%
# original cell 12
from google.colab import files

uploaded_manifest = files.upload()

if "split_manifest.csv" in uploaded_manifest:
    print("SUCCESS: Manifest uploaded.")
    print("Size:", len(uploaded_manifest["split_manifest.csv"]), "bytes")
else:
    print("ERROR: Manifest missing.")

# %%
# original cell 13
import paddle
import paddleocr
import numpy
import cv2

print("PaddlePaddle:", paddle.__version__)
print("PaddleOCR:", paddleocr.__version__)
print("NumPy:", numpy.__version__)
print("OpenCV:", cv2.__version__)

print("\nGPU:", paddle.device.get_device())
print("CUDA:", paddle.device.is_compiled_with_cuda())

print("\nSUCCESS: All imports completed.")

# %%
# original cell 14
import sys
import os

print("Python version:", sys.version)

print("\nGPU verification:")
# !nvidia-smi

print("\nWorking directory:", os.getcwd())

# %%
# original cell 15
# !python -m pip install paddlepaddle-gpu==3.2.2 \
#    -i https://www.paddlepaddle.org.cn/packages/stable/cu126/

# %%
# original cell 16
import paddle

print("Paddle version:", paddle.__version__)
print("CUDA support:", paddle.device.is_compiled_with_cuda())

paddle.set_device("gpu:0")

x = paddle.randn([500, 500])
y = paddle.matmul(x, x)

print("GPU computation successful!")
print("Device:", y.place)

# %%
# original cell 17
# !python -m pip install paddleocr==3.8.0

# %%
# original cell 18
import paddle
import paddleocr

print("PaddlePaddle:", paddle.__version__)
print("PaddleOCR:", paddleocr.__version__)
print("GPU:", paddle.device.get_device())

print("\nAll imports successful!")

# %%
# original cell 19
import importlib.metadata as md

for package in [
    "torch",
    "paddlepaddle-gpu",
    "nvidia-nccl-cu12",
    "nvidia-cudnn-cu12",
    "nvidia-cusparselt-cu12"
]:
    print(package, md.version(package))

# %%
# original cell 20
import importlib.util

print("ONNX Runtime installed:",
      importlib.util.find_spec("onnxruntime") is not None)

print("PyMuPDF installed:",
      importlib.util.find_spec("fitz") is not None)

# %%
# original cell 21
# !python -m pip install onnxruntime-gpu

# %%
# original cell 22
import onnxruntime as ort

print("ONNX Runtime:", ort.__version__)
print("Available providers:", ort.get_available_providers())

if "CUDAExecutionProvider" in ort.get_available_providers():
    print("\nSUCCESS: ONNX GPU support detected.")
else:
    print("\nWARNING: CUDA provider unavailable.")

# %%
# original cell 23
from paddleocr import TextDetection

print("PaddleOCR import successful!")

# %%
# original cell 24
# !python -m pip install rapidocr onnxruntime-gpu pymupdf

# %%
# original cell 25
from rapidocr import RapidOCR

engine = RapidOCR()
print("RapidOCR initialized successfully")

# %%
# original cell 26
import fitz
import numpy as np

pdf_path = "/content/INV-CDIP-200/krbj0062.pdf"

doc = fitz.open(pdf_path)
page = doc[0]
pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
    pix.height, pix.width, pix.n
)

result = engine(img)

print("Detected text regions:", len(result.txts))

for text, score, box in zip(result.txts, result.scores, result.boxes):
    print(f"{text} | confidence={score:.3f} | box={box.tolist()}")

# %%
# original cell 27
import os

print("Files in /content:")
print(os.listdir("/content"))

# %%
# original cell 28
from google.colab import files

uploaded = files.upload()

# %%
# original cell 29
import zipfile

zip_path = "/content/INV-CDIP-DEV-200.zip"

with zipfile.ZipFile(zip_path, "r") as z:
    names = z.namelist()
    print("Total ZIP entries:", len(names))
    print("\nFirst 15 entries:")
    for name in names[:15]:
        print(name)

# %%
# original cell 30
from pathlib import PureWindowsPath
from collections import Counter

with zipfile.ZipFile(zip_path, "r") as z:
    folders = Counter(PureWindowsPath(name).parts[0] for name in z.namelist())
    print("Folders and file counts:")
    for folder, count in folders.items():
        print(folder, count)

    print("\nExample PDF paths:")
    pdfs = [name for name in z.namelist() if name.lower().endswith(".pdf")]
    for name in pdfs[:5]:
        print(name)

    print("Total PDFs:", len(pdfs))

# %%
# original cell 31
import os
from pathlib import PureWindowsPath

extract_dir = "/content/INV-CDIP-200"
os.makedirs(extract_dir, exist_ok=True)

with zipfile.ZipFile(zip_path, "r") as z:
    for name in z.namelist():
        parts = PureWindowsPath(name).parts
        target = os.path.join(extract_dir, *parts)

        if name.endswith("/"):
            os.makedirs(target, exist_ok=True)
        else:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with z.open(name) as src, open(target, "wb") as dst:
                dst.write(src.read())

print("PDFs:", len(os.listdir(os.path.join(extract_dir, "pdfs"))))
print("Annotations:", len(os.listdir(os.path.join(extract_dir, "annotation"))))

# %%
# original cell 32
import pymupdf
import numpy as np
import os

pdf_path = "/content/INV-CDIP-200/pdfs/krbj0062.pdf"

print("PDF exists:", os.path.exists(pdf_path))

if os.path.exists(pdf_path):
    doc = pymupdf.open(pdf_path)
    page = doc[0]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
        pix.height, pix.width, pix.n
    )

    result = engine(img)

    print("Detected text regions:", len(result.txts))

    for text, score, box in zip(result.txts, result.scores, result.boxes):
        print(f"{text} | confidence={score:.3f} | box={box.tolist()}")
else:
    print("PDF not found. Do not continue.")

# %%
# original cell 33
import json

annotation_path = "/content/INV-CDIP-200/annotation/krbj0062.json"

with open(annotation_path, "r") as f:
    annotation = json.load(f)

print("Image dimensions:", annotation["image_dims"])
print("\nGround-truth fields:")

for item in annotation["Fields"]:
    print(
        item["key"]["tag"],
        "|",
        item["value"]["label"],
        "|",
        "bbox:",
        item["value"]["bbox"]
    )

# %%
# original cell 34
doc = pymupdf.open(pdf_path)
page = doc[0]

height, width = annotation["image_dims"][:2]

scale_x = width / page.rect.width
scale_y = height / page.rect.height

pix = page.get_pixmap(
    matrix=pymupdf.Matrix(scale_x, scale_y),
    colorspace=pymupdf.csGRAY,
    alpha=False
)

img = np.frombuffer(
    pix.samples, dtype=np.uint8
).reshape(pix.height, pix.width)

print("Expected dimensions:", (height, width))
print("Rendered dimensions:", img.shape)

# %%
# original cell 35
height, width = map(int, annotation["image_dims"][:2])

scale_x = width / page.rect.width
scale_y = height / page.rect.height

pix = page.get_pixmap(
    matrix=pymupdf.Matrix(scale_x, scale_y),
    colorspace=pymupdf.csGRAY,
    alpha=False
)

img = np.frombuffer(
    pix.samples, dtype=np.uint8
).reshape(pix.height, pix.width)

print("Expected dimensions:", (height, width))
print("Rendered dimensions:", img.shape)

# %%
# original cell 36
import json

dims = json.loads(annotation["image_dims"])
height, width = map(int, dims[:2])

scale_x = width / page.rect.width
scale_y = height / page.rect.height

pix = page.get_pixmap(
    matrix=pymupdf.Matrix(scale_x, scale_y),
    colorspace=pymupdf.csGRAY,
    alpha=False
)

img = np.frombuffer(
    pix.samples, dtype=np.uint8
).reshape(pix.height, pix.width)

print("Expected dimensions:", (height, width))
print("Rendered dimensions:", img.shape)

# %%
# original cell 37
result = engine(img)

print("Detected regions:", len(result.txts))

for text, score, box in zip(result.txts, result.scores, result.boxes):
    print(f"{text} | {score:.3f} | {box.tolist()}")

# %%
# original cell 38
def iou(box_a, box_b):
    x1 = max(box_a[0], box_b[0])
    y1 = max(box_a[1], box_b[1])
    x2 = min(box_a[2], box_b[2])
    y2 = min(box_a[3], box_b[3])

    intersection = max(0, x2 - x1) * max(0, y2 - y1)

    area_a = (box_a[2] - box_a[0]) * (box_a[3] - box_a[1])
    area_b = (box_b[2] - box_b[0]) * (box_b[3] - box_b[1])

    return intersection / (area_a + area_b - intersection)


for item in annotation["Fields"]:
    field = item["value"]["label"]
    gt_box = item["value"]["bbox"]

    gt = [
        gt_box["xmin"], gt_box["ymin"],
        gt_box["xmax"], gt_box["ymax"]
    ]

    matches = []

    for text, score, polygon in zip(
        result.txts, result.scores, result.boxes
    ):
        xs = [point[0] for point in polygon]
        ys = [point[1] for point in polygon]
        pred_box = [min(xs), min(ys), max(xs), max(ys)]

        overlap = iou(gt, pred_box)

        if overlap > 0:
            matches.append((text, score, overlap))

    print("\nField:", field)
    print("Ground truth:", item["value"].get("tag"))
    print("Best OCR matches:", sorted(
        matches, key=lambda x: x[2], reverse=True
    )[:3])

# %%
# original cell 39
def run_ocr_on_pdf(pdf_path):
    doc = pymupdf.open(pdf_path)
    pages_output = []

    for page_number, page in enumerate(doc, start=1):
        pix = page.get_pixmap(
            matrix=pymupdf.Matrix(
                int(json.loads(annotation["image_dims"])[1]) / page.rect.width,
                int(json.loads(annotation["image_dims"])[0]) / page.rect.height
            ),
            colorspace=pymupdf.csGRAY,
            alpha=False
        )

        img = np.frombuffer(
            pix.samples, dtype=np.uint8
        ).reshape(pix.height, pix.width)

        result = engine(img)

        pages_output.append({
            "page": page_number,
            "texts": list(result.txts),
            "scores": list(result.scores),
            "boxes": result.boxes.tolist(),
            "time_seconds": result.elapse
        })

    doc.close()
    return pages_output


print("Multi-page OCR function created.")

# %%
# original cell 40
from collections import Counter

pdf_dir = "/content/INV-CDIP-200/pdfs"

page_counts = Counter()

for filename in os.listdir(pdf_dir):
    if filename.lower().endswith(".pdf"):
        doc = pymupdf.open(os.path.join(pdf_dir, filename))
        page_counts[len(doc)] += 1
        doc.close()

print("PDF page-count distribution:")
for pages, count in sorted(page_counts.items()):
    print(f"{pages} page(s): {count} PDFs")

# %%
# original cell 41
for filename in os.listdir(pdf_dir):
    if filename.endswith(".pdf"):
        path = os.path.join(pdf_dir, filename)
        doc = pymupdf.open(path)

        if len(doc) > 1:
            doc_id = os.path.splitext(filename)[0]
            annotation_path = f"/content/INV-CDIP-200/annotation/{doc_id}.json"

            with open(annotation_path, "r") as f:
                sample = json.load(f)

            print("Document:", doc_id)
            print("PDF pages:", len(doc))
            print("Annotation keys:", list(sample.keys()))
            print("Image dimensions:", sample.get("image_dims"))
            print("First field:", sample["Fields"][0])
            doc.close()
            break

# %%
# original cell 42
doc_path = "/content/INV-CDIP-200/pdfs/tphh0144.pdf"
doc = pymupdf.open(doc_path)

print("Annotation dimensions:", json.loads(sample["image_dims"])[:2])
print("\nPDF page dimensions:")

for i, page in enumerate(doc, start=1):
    print(
        f"Page {i}:",
        round(page.rect.width, 2),
        "x",
        round(page.rect.height, 2)
    )

print("\nAnnotation field count:", len(sample["Fields"]))
doc.close()

# %%
# original cell 43
import re

def normalize(text):
    return re.sub(r"[^a-z0-9]", "", str(text).lower())

gt_values = [
    item["value"]["tag"]
    for item in sample["Fields"]
    if item["value"]["tag"]
]

print("Ground-truth values:", gt_values)

doc = pymupdf.open(doc_path)
height, width = map(int, json.loads(sample["image_dims"])[:2])

for page_no, page in enumerate(doc, start=1):
    sx = width / page.rect.width
    sy = height / page.rect.height

    pix = page.get_pixmap(
        matrix=pymupdf.Matrix(sx, sy),
        colorspace=pymupdf.csGRAY,
        alpha=False
    )

    image_array = np.frombuffer(
        pix.samples, dtype=np.uint8
    ).reshape(pix.height, pix.width)

    output = engine(image_array)
    detected = list(output.txts)

    hits = [
        value for value in gt_values
        if any(normalize(value) in normalize(text) for text in detected)
    ]

    print(f"Page {page_no}: {len(detected)} regions | Matching values: {hits}")

doc.close()

# %%
# original cell 44
doc = pymupdf.open(doc_path)
page = doc[0]

pix = page.get_pixmap(
    matrix=pymupdf.Matrix(
        width / page.rect.width,
        height / page.rect.height
    ),
    colorspace=pymupdf.csGRAY,
    alpha=False
)

page1_img = np.frombuffer(
    pix.samples, dtype=np.uint8
).reshape(pix.height, pix.width)

page1_result = engine(page1_img)

for item in sample["Fields"]:
    value = item["value"]
    gt = value["bbox"]

    gt_box = [
        gt["xmin"], gt["ymin"],
        gt["xmax"], gt["ymax"]
    ]

    matches = []

    for text, score, polygon in zip(
        page1_result.txts,
        page1_result.scores,
        page1_result.boxes
    ):
        xs = [p[0] for p in polygon]
        ys = [p[1] for p in polygon]
        pred = [min(xs), min(ys), max(xs), max(ys)]

        overlap = iou(gt_box, pred)

        if overlap > 0:
            matches.append((text, round(float(overlap), 3)))

    print(value["label"], "|", value["tag"])
    print("Best overlaps:", sorted(
        matches, key=lambda x: x[1], reverse=True
    )[:3])

doc.close()

# %%
# original cell 45
annotation_dir = "/content/INV-CDIP-200/annotation"

for filename in sorted(os.listdir(annotation_dir))[:5]:
    path = os.path.join(annotation_dir, filename)

    with open(path, "r") as f:
        data = json.load(f)

    print(filename, "->", json.loads(data["image_dims"])[:2])

# %%
# original cell 46
def run_ocr_on_pdf(pdf_path, annotation_path):
    with open(annotation_path, "r") as f:
        annotation_data = json.load(f)

    height, width = map(
        int, json.loads(annotation_data["image_dims"])[:2]
    )

    doc = pymupdf.open(pdf_path)
    pages_output = []

    for page_number, page in enumerate(doc, start=1):
        scale_x = width / page.rect.width
        scale_y = height / page.rect.height

        pix = page.get_pixmap(
            matrix=pymupdf.Matrix(scale_x, scale_y),
            colorspace=pymupdf.csGRAY,
            alpha=False
        )

        image_array = np.frombuffer(
            pix.samples, dtype=np.uint8
        ).reshape(pix.height, pix.width)

        result = engine(image_array)

        pages_output.append({
            "page": page_number,
            "texts": list(result.txts),
            "scores": [float(s) for s in result.scores],
            "boxes": result.boxes.tolist()
        })

    doc.close()
    return pages_output

print("Updated OCR function created.")

# %%
# original cell 47
test_output = run_ocr_on_pdf(
    "/content/INV-CDIP-200/pdfs/tphh0144.pdf",
    "/content/INV-CDIP-200/annotation/tphh0144.json"
)

print("Pages processed:", len(test_output))

for page in test_output:
    print(
        f"Page {page['page']}: "
        f"{len(page['texts'])} text regions detected"
    )

# %%
# original cell 48
import time
from tqdm.auto import tqdm

pdf_dir = "/content/INV-CDIP-200/pdfs"
annotation_dir = "/content/INV-CDIP-200/annotation"
output_path = "/content/dev_ocr_results.jsonl"

pdf_files = sorted(
    f for f in os.listdir(pdf_dir)
    if f.lower().endswith(".pdf")
)

completed = []
failed = []

start_time = time.time()

with open(output_path, "w") as out:
    for filename in tqdm(pdf_files, desc="Processing PDFs"):
        doc_id = os.path.splitext(filename)[0]

        try:
            pages = run_ocr_on_pdf(
                os.path.join(pdf_dir, filename),
                os.path.join(annotation_dir, doc_id + ".json")
            )

            record = {
                "document_id": doc_id,
                "pages": pages
            }

            out.write(json.dumps(record) + "\n")
            completed.append(doc_id)

        except Exception as e:
            failed.append({
                "document_id": doc_id,
                "error": str(e)
            })

elapsed = time.time() - start_time

print("Completed:", len(completed))
print("Failed:", len(failed))
print("Time taken:", round(elapsed / 60, 2), "minutes")
print("Output:", output_path)

# %%
# original cell 49
from google.colab import drive
import shutil
import os

drive.mount('/content/drive')

save_dir = "/content/drive/MyDrive/INV-CDIP-Assignment"
os.makedirs(save_dir, exist_ok=True)

shutil.copy2(
    "/content/dev_ocr_results.jsonl",
    save_dir
    + "/dev_ocr_results.jsonl"
)

print("Saved:", os.path.exists(
    save_dir + "/dev_ocr_results.jsonl"
))

# %%
# original cell 50
from google.colab import files

files.download("/content/dev_ocr_results.jsonl")

# %%
# original cell 51
import json

with open("/content/dev_ocr_results.jsonl", "r") as f:
    first_record = json.loads(f.readline())

print("Document:", first_record["document_id"])
print("Pages:", len(first_record["pages"]))

for page in first_record["pages"]:
    print(
        f"Page {page['page']}: "
        f"{len(page['texts'])} text regions"
    )

print("\nSample extracted text:")
for text in first_record["pages"][0]["texts"][:15]:
    print(text)

# %%
# original cell 52
annotation_path = "/content/INV-CDIP-200/annotation/ffcy0002.json"

with open(annotation_path, "r") as f:
    gt_data = json.load(f)

print("GROUND-TRUTH ANNOTATIONS\n")

for item in gt_data["Fields"]:
    print(
        "Field:", item["value"]["label"],
        "| Value:", item["value"]["tag"],
        "| Box:", item["value"]["bbox"]
    )

print("\nOCR TEXT — PAGE 1\n")

for text in first_record["pages"][0]["texts"]:
    print(text)

# %%
# original cell 53
page = first_record["pages"][0]

for text, box in zip(page["texts"], page["boxes"]):
    xs = [p[0] for p in box]
    ys = [p[1] for p in box]

    print(
        text,
        "| X:", round(min(xs)),
        "| Y:", round(min(ys))
    )

# %%
# original cell 54
from collections import Counter

field_counts = Counter()

for filename in os.listdir(annotation_dir):
    if filename.endswith(".json"):
        with open(os.path.join(annotation_dir, filename)) as f:
            data = json.load(f)

        for item in data["Fields"]:
            field_counts[item["value"]["label"]] += 1

for field in [
    "Invoice_number", "Invoice_date", "due_date",
    "Purchase_order", "total_amount",
    "amount_due", "total_tax_amount"
]:
    print(f"{field}: {field_counts[field]}")

# %%
# original cell 55
for filename in sorted(os.listdir(annotation_dir)):
    if not filename.endswith(".json"):
        continue

    with open(os.path.join(annotation_dir, filename)) as f:
        data = json.load(f)

    values = [
        item["value"]["tag"]
        for item in data["Fields"]
        if item["value"]["label"] == "Invoice_number"
    ]

    if values:
        print(filename, "->", values)

# %%
# original cell 56
ocr_records = {}

with open("/content/dev_ocr_results.jsonl") as f:
    for line in f:
        record = json.loads(line)
        ocr_records[record["document_id"]] = record

count = 0

for filename in sorted(os.listdir(annotation_dir)):
    if not filename.endswith(".json"):
        continue

    doc_id = filename[:-5]

    with open(os.path.join(annotation_dir, filename)) as f:
        data = json.load(f)

    values = [
        x["value"]["tag"]
        for x in data["Fields"]
        if x["value"]["label"] == "Invoice_number"
    ]

    if not values:
        continue

    print("\nDOCUMENT:", doc_id, "| Expected:", values)

    for page in ocr_records[doc_id]["pages"]:
        for i, text in enumerate(page["texts"]):
            if any(k in text.lower() for k in ["invoice", "inv. no", "bill no"]):
                print("Page:", page["page"])
                print("Context:", page["texts"][max(0,i-1):i+3])

    count += 1
    if count == 10:
        break

# %%
# original cell 57
import re

def extract_invoice_number(pages):
    labels = re.compile(
        r"\b(?:INVOICE\s*(?:NUMBER|NO\.?|#)|INV\.?\s*NO\.?)\b",
        re.IGNORECASE
    )

    for page in pages:
        texts = page["texts"]

        for i, text in enumerate(texts):
            match = labels.search(text)

            if not match:
                continue

            # Value may be in the same OCR region as the label
            remainder = text[match.end():].strip(" :#.-")

            if remainder:
                return remainder, page["page"]

            # Or in the next OCR region
            if i + 1 < len(texts):
                candidate = texts[i + 1].strip(" :#.-")
                if candidate:
                    return candidate, page["page"]

    return None, None


for doc_id in [
    "ffcy0002", "fflb0108", "ffyb0108", "fgwd0023",
    "fhfy0085", "fjmp0115", "fjvp0060", "fkwb0046",
    "fmcw0012", "fmjb0108"
]:
    value, page = extract_invoice_number(
        ocr_records[doc_id]["pages"]
    )
    print(doc_id, "->", value, "| Page:", page)

# %%
# original cell 58
for doc_id in ["ffyb0108", "fkwb0046"]:
    print("\nDOCUMENT:", doc_id)

    for page in ocr_records[doc_id]["pages"]:
        print("\nPAGE:", page["page"])

        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            print(
                text,
                "| X:", round(min(xs)),
                "| Y:", round(min(ys))
            )


# %%
# original cell 59
doc_id = "ffyb0108"

for page in ocr_records[doc_id]["pages"]:
    print("\nPAGE:", page["page"])

    for text, box in zip(page["texts"], page["boxes"]):
        xs = [p[0] for p in box]
        ys = [p[1] for p in box]

        print(text, "| X:", round(min(xs)), "| Y:", round(min(ys)))

# %%
# original cell 60
def extract_invoice_number_spatial(pages):
    label_pattern = re.compile(
        r"\b(?:INVOICE\s*(?:NUMBER|NO\.?|#)|INV\.?\s*NO\.?)\b",
        re.IGNORECASE
    )

    for page in pages:
        items = []

        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            items.append({
                "text": text.strip(),
                "x": sum(xs) / len(xs),
                "y": sum(ys) / len(ys)
            })

        for label in items:
            if not label_pattern.search(label["text"]):
                continue

            candidates = [
                item for item in items
                if item is not label
                and abs(item["x"] - label["x"]) < 100
                and 0 < abs(item["y"] - label["y"]) < 100
            ]

            if candidates:
                best = min(
                    candidates,
                    key=lambda item: abs(item["y"] - label["y"])
                )
                return best["text"], page["page"]

    return None, None


for doc_id in [
    "ffcy0002", "fflb0108", "ffyb0108", "fgwd0023",
    "fhfy0085", "fjmp0115", "fjvp0060", "fkwb0046",
    "fmcw0012", "fmjb0108"
]:
    value, page = extract_invoice_number_spatial(
        ocr_records[doc_id]["pages"]
    )
    print(doc_id, "->", value, "| Page:", page)

# %%
# original cell 61
for doc_id in ["ffcy0002", "fgwd0023", "fhfy0085",
               "fjmp0115", "fjvp0060", "fmcw0012", "fmjb0108"]:

    print("\n==========", doc_id, "==========")

    for page in ocr_records[doc_id]["pages"]:
        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            if re.search(r"INVOICE|INV\.?|NUMBER|NO\.?", text, re.I):
                print(
                    text,
                    "| X:", round(min(xs)),
                    "| Y:", round(min(ys))
                )

# %%
# original cell 62
def extract_invoice_number_v2(pages):
    label_pattern = re.compile(
        r"\b(?:INVOICE\s*(?:NUMBER|NO\.?|#)|INV\.?\s*NO\.?)\b",
        re.IGNORECASE
    )

    for page in pages:
        texts = page["texts"]
        boxes = page["boxes"]

        # First: extract from the same OCR region
        for text in texts:
            match = label_pattern.search(text)

            if match:
                value = text[match.end():].strip(" :#.-")

                if value:
                    return value, page["page"]

        # Second: find a value in a nearby OCR region
        items = []

        for text, box in zip(texts, boxes):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            items.append({
                "text": text.strip(),
                "x": sum(xs) / len(xs),
                "y": sum(ys) / len(ys)
            })

        for label in items:
            if not label_pattern.search(label["text"]):
                continue

            candidates = [
                item for item in items
                if item is not label
                and abs(item["x"] - label["x"]) < 100
                and abs(item["y"] - label["y"]) < 100
            ]

            if candidates:
                best = min(
                    candidates,
                    key=lambda item: (
                        abs(item["x"] - label["x"]) +
                        abs(item["y"] - label["y"])
                    )
                )

                return best["text"], page["page"]

    return None, None


for doc_id in [
    "ffcy0002", "fflb0108", "ffyb0108", "fgwd0023",
    "fhfy0085", "fjmp0115", "fjvp0060", "fkwb0046",
    "fmcw0012", "fmjb0108"
]:
    value, page = extract_invoice_number_v2(
        ocr_records[doc_id]["pages"]
    )
    print(doc_id, "->", value, "| Page:", page)


# %%
# original cell 63
for doc_id in ["ffcy0002", "fflb0108", "fhfy0085", "fjvp0060", "fmjb0108"]:

    print("\n==========", doc_id, "==========")

    page = ocr_records[doc_id]["pages"][0]

    for text, box in zip(page["texts"], page["boxes"]):
        xs = [p[0] for p in box]
        ys = [p[1] for p in box]

        print(
            f"X={min(xs):.0f}, Y={min(ys):.0f} | {text}"
        )

# %%
# original cell 64
def extract_invoice_number_v3(pages):
    label_pattern = re.compile(
        r"\b(?:INVOICE\s*(?:NUMBER|NO\.?|#)|INV\.?\s*NO\.?)\b",
        re.IGNORECASE
    )

    for page in pages:
        items = []

        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            items.append({
                "text": text.strip(),
                "x": sum(xs) / len(xs),
                "y": sum(ys) / len(ys)
            })

        for label in items:
            match = label_pattern.search(label["text"])

            if not match:
                continue

            # First: value after label in the same OCR region
            value = label["text"][match.end():].strip(" :#.-")
            if value:
                return value, page["page"]

            candidates = [
                item for item in items
                if item is not label
                and abs(item["y"] - label["y"]) < 35
                and abs(item["x"] - label["x"]) < 500
                and item["text"]
            ]

            # Prefer candidates on the same horizontal line
            same_line = [
                item for item in candidates
                if abs(item["y"] - label["y"]) < 15
            ]

            if same_line:
                right = [
                    item for item in same_line
                    if item["x"] > label["x"]
                ]

                if right:
                    best = min(right, key=lambda x: x["x"])
                    return best["text"], page["page"]

            # Otherwise check directly above or below
            if candidates:
                best = min(
                    candidates,
                    key=lambda x: (
                        abs(x["y"] - label["y"]) +
                        abs(x["x"] - label["x"])
                    )
                )
                return best["text"], page["page"]

    return None, None


for doc_id in [
    "ffcy0002", "fflb0108", "ffyb0108", "fgwd0023",
    "fhfy0085", "fjmp0115", "fjvp0060", "fkwb0046",
    "fmcw0012", "fmjb0108"
]:
    value, page = extract_invoice_number_v3(
        ocr_records[doc_id]["pages"]
    )
    print(doc_id, "->", value, "| Page:", page)

# %%
# original cell 65
def extract_invoice_number_v4(pages):
    label_pattern = re.compile(
        r"\b(?:INVOICE\s*(?:NUMBER|NO\.?|#)|INV\.?\s*NO\.?)\b",
        re.IGNORECASE
    )

    for page in pages:
        items = []

        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            items.append({
                "text": text.strip(),
                "x": sum(xs) / len(xs),
                "y": sum(ys) / len(ys)
            })

        for label in items:
            match = label_pattern.search(label["text"])
            if not match:
                continue

            value = label["text"][match.end():].strip(" :#.-")
            if value:
                return value, page["page"]

            candidates = [
                item for item in items
                if item is not label
                and abs(item["x"] - label["x"]) < 500
                and abs(item["y"] - label["y"]) < 60
            ]

            # Prefer same-line values to the right
            same_line = [
                item for item in candidates
                if abs(item["y"] - label["y"]) < 15
                and item["x"] > label["x"]
            ]

            # For invoice number labels, check below as well
            below = [
                item for item in candidates
                if 0 < item["y"] - label["y"] < 35
                and abs(item["x"] - label["x"]) < 100
            ]

            if below:
                return min(
                    below,
                    key=lambda item: abs(item["y"] - label["y"])
                )["text"], page["page"]

            if same_line:
                return min(
                    same_line,
                    key=lambda item: item["x"]
                )["text"], page["page"]

    return None, None


for doc_id in [
    "ffcy0002", "fflb0108", "ffyb0108", "fgwd0023",
    "fhfy0085", "fjmp0115", "fjvp0060", "fkwb0046",
    "fmcw0012", "fmjb0108"
]:
    value, page = extract_invoice_number_v4(
        ocr_records[doc_id]["pages"]
    )
    print(doc_id, "->", value, "| Page:", page)

# %%
# original cell 66
results = []

for doc_id, record in ocr_records.items():
    annotation_path = os.path.join(
        annotation_dir, doc_id + ".json"
    )

    with open(annotation_path) as f:
        annotation = json.load(f)

    expected = []

    for field in annotation["Fields"]:
        if field["key"]["tag"] == "Invoice_number":
            expected.append(field["value"]["tag"])

    if not expected:
        continue

    predicted, page = extract_invoice_number_v3(record["pages"])

    results.append({
        "document": doc_id,
        "expected": expected,
        "predicted": predicted,
        "match": predicted in expected if predicted else False
    })

correct = sum(r["match"] for r in results)

print("Documents evaluated:", len(results))
print("Correct:", correct)
print("Incorrect:", len(results) - correct)
print("Accuracy:", round(correct / len(results) * 100, 2), "%")

# %%
# original cell 67
import os
import json

print("Annotation directory:", annotation_dir)
print("Files found:", len(os.listdir(annotation_dir)))

sample_file = os.listdir(annotation_dir)[0]

with open(os.path.join(annotation_dir, sample_file)) as f:
    sample = json.load(f)

print("Sample file:", sample_file)
print("Top-level keys:", sample.keys())
print("First field:")
print(json.dumps(sample["Fields"][0], indent=2))

# %%
# original cell 68
results = []

for doc_id, record in ocr_records.items():
    annotation_path = os.path.join(
        annotation_dir, doc_id + ".json"
    )

    with open(annotation_path) as f:
        annotation = json.load(f)

    expected = [
        field["value"]["tag"]
        for field in annotation["Fields"]
        if field["value"]["label"] == "Invoice_number"
    ]

    if not expected:
        continue

    predicted, page = extract_invoice_number_v3(record["pages"])

    results.append({
        "document": doc_id,
        "expected": expected,
        "predicted": predicted,
        "match": predicted in expected if predicted else False
    })

correct = sum(r["match"] for r in results)

print("Documents evaluated:", len(results))
print("Correct:", correct)
print("Incorrect:", len(results) - correct)

if results:
    print("Accuracy:", round(correct / len(results) * 100, 2), "%")
else:
    print("No annotated invoice numbers found.")

# %%
# original cell 69
wrong = [r for r in results if not r["match"]]

for r in wrong[:20]:
    print(
        r["document"],
        "| Expected:", r["expected"],
        "| Predicted:", r["predicted"]
    )

# %%
# original cell 70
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


normalization_correct = sum(
    normalize_invoice_number(r["predicted"]) ==
    normalize_invoice_number(expected)
    for r in results
    for expected in r["expected"]
)

print("Correct after normalization:", normalization_correct)
print("Documents evaluated:", len(results))
print(
    "Normalized accuracy:",
    round(normalization_correct / len(results) * 100, 2),
    "%"
)

# %%
# original cell 71
from collections import Counter

error_types = Counter()

for r in results:
    if r["match"]:
        continue

    predicted = r["predicted"]

    if predicted is None:
        error_types["No prediction"] += 1
    elif predicted.upper() in [
        "PAGE", "INVOICE DATE", "AMOUNT",
        "COMMISSIONABLE", "DAGE"
    ]:
        error_types["Wrong field selected"] += 1
    elif normalize_invoice_number(predicted) in [
        normalize_invoice_number(x) for x in r["expected"]
    ]:
        error_types["Formatting difference"] += 1
    else:
        error_types["Wrong OCR value or extraction"] += 1

print(error_types)

# %%
# original cell 72
missing = [
    r for r in results
    if r["predicted"] is None
]

for r in missing[:10]:
    doc_id = r["document"]

    print("\n==========", doc_id, "==========")

    for page in ocr_records[doc_id]["pages"]:
        for text in page["texts"]:
            if re.search(
                r"INVOICE|INV|NUMBER|BILL|REFERENCE",
                text,
                re.IGNORECASE
            ):
                print(text)

# %%
# original cell 73
invoice_label_pattern = re.compile(
    r"""
    \b(?:
        INVOICE\s*(?:NUMBER|NUMBE[R]?|NUHBER|NO\.?|#)
        |
        INVOICE\s*[#:=]
        |
        INV\.?\s*(?:NO\.?|NUMBER|#)
    )\b
    """,
    re.IGNORECASE | re.VERBOSE
)

test_labels = [
    "INVOICE N-32-0386",
    "Invoice #: 1550-1",
    "INVOICE NUMBER:",
    "INVOICE NUHBER",
    "Invoice #",
    "INVOICE DATE",
    "YOUR ORDER NUMBER"
]

for text in test_labels:
    print(text, "->", bool(invoice_label_pattern.search(text)))

# %%
# original cell 74
invoice_label_pattern = re.compile(
    r"\b(?:INVOICE\s*(?:NUMBER|NUMBE[R]?|NUHBER|NO\.?|#)|INVOICE\s*[#:=]|INV\.?\s*(?:NO\.?|NUMBER|#))",
    re.IGNORECASE
)

test_labels = [
    "INVOICE N-32-0386",
    "Invoice #: 1550-1",
    "INVOICE NUMBER:",
    "INVOICE NUHBER",
    "Invoice #",
    "INVOICE DATE",
    "YOUR ORDER NUMBER"
]

for text in test_labels:
    print(text, "->", bool(invoice_label_pattern.search(text)))

# %%
# original cell 75
invoice_label_pattern = re.compile(
    r"\b(?:INVOICE\s*(?:NUMBER|NUMBE[R]?|NUHBER|NO\.?|#|N[-:])|INVOICE\s*[#:=]|INV\.?\s*(?:NO\.?|NUMBER|#))",
    re.IGNORECASE
)

for text in test_labels:
    print(text, "->", bool(invoice_label_pattern.search(text)))

# %%
# original cell 76
def extract_invoice_number_v5(pages):
    for page in pages:
        items = []

        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            items.append({
                "text": text.strip(),
                "x": sum(xs) / len(xs),
                "y": sum(ys) / len(ys)
            })

        for label in items:
            match = invoice_label_pattern.search(label["text"])

            if not match:
                continue

            value = label["text"][match.end():].strip(" :#.-")

            if value:
                return value, page["page"]

            candidates = [
                item for item in items
                if item is not label
                and abs(item["x"] - label["x"]) < 500
                and abs(item["y"] - label["y"]) < 60
            ]

            same_line = [
                item for item in candidates
                if abs(item["y"] - label["y"]) < 15
                and item["x"] > label["x"]
            ]

            if same_line:
                best = min(same_line, key=lambda item: item["x"])
                return best["text"], page["page"]

    return None, None


v5_correct = 0

for r in results:
    predicted, _ = extract_invoice_number_v5(
        ocr_records[r["document"]]["pages"]
    )

    if normalize_invoice_number(predicted) in [
        normalize_invoice_number(x) for x in r["expected"]
    ]:
        v5_correct += 1

print("Version 5 correct:", v5_correct)
print("Documents evaluated:", len(results))
print("Accuracy:", round(v5_correct / len(results) * 100, 2), "%")

# %%
# original cell 77
v5_wrong = []

for r in results:
    predicted, page = extract_invoice_number_v5(
        ocr_records[r["document"]]["pages"]
    )

    if normalize_invoice_number(predicted) not in [
        normalize_invoice_number(x) for x in r["expected"]
    ]:
        v5_wrong.append({
            "document": r["document"],
            "expected": r["expected"],
            "predicted": predicted
        })

print("Remaining errors:", len(v5_wrong))

for r in v5_wrong[:25]:
    print(
        r["document"],
        "| Expected:", r["expected"],
        "| Predicted:", r["predicted"]
    )

# %%
# original cell 78
inspect_ids = [
    "ffyb0108",
    "fybn0018",
    "ggyv0040",
    "gmlv0002",
    "hpnj0035"
]

for doc_id in inspect_ids:
    print("\n==========", doc_id, "==========")

    for page in ocr_records[doc_id]["pages"]:
        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            print(
                f"X={min(xs):.0f}, Y={min(ys):.0f} | {text}"
            )


# %%
# original cell 79
def extract_inline_invoice_number(text):
    patterns = [
        r"\bINVOICE\s+(N[-:][A-Z0-9/-]+)",
        r"\bINVOICE\s*(#\s*[A-Z0-9/-]+)",
        r"\bINVOICE\s+(?:NUMBER|NO\.?)\s*[:#]?\s*([A-Z0-9][A-Z0-9/-]*)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1).replace(" ", "")

    return None


test_values = [
    "INVOICE N-32-0386",
    "Invoice #1198",
    "Invoice No. 0-903-7",
    "INVOICE NUMBER: 17795",
    "INVOICE DATE"
]

for text in test_values:
    print(text, "->", extract_inline_invoice_number(text))

# %%
# original cell 80
def extract_invoice_number_v6(pages):
    for page in pages:
        items = []

        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            items.append({
                "text": text.strip(),
                "x": sum(xs) / len(xs),
                "y": sum(ys) / len(ys)
            })

        # First: extract a complete value embedded in an OCR region
        for item in items:
            value = extract_inline_invoice_number(item["text"])
            if value:
                return value, page["page"]

        # Second: identify invoice-number labels
        for label in items:
            match = invoice_label_pattern.search(label["text"])

            if not match:
                continue

            # Check values to the right on the same line
            candidates = [
                item for item in items
                if item is not label
                and item["x"] > label["x"]
                and abs(item["y"] - label["y"]) < 15
                and item["x"] - label["x"] < 500
            ]

            if candidates:
                best = min(candidates, key=lambda item: item["x"])
                return best["text"], page["page"]

            # Check directly below the label
            below = [
                item for item in items
                if item is not label
                and 0 < item["y"] - label["y"] < 35
                and abs(item["x"] - label["x"]) < 100
            ]

            if below:
                best = min(
                    below,
                    key=lambda item: item["y"] - label["y"]
                )
                return best["text"], page["page"]

    return None, None


v6_correct = 0

for r in results:
    predicted, _ = extract_invoice_number_v6(
        ocr_records[r["document"]]["pages"]
    )

    if normalize_invoice_number(predicted) in [
        normalize_invoice_number(x) for x in r["expected"]
    ]:
        v6_correct += 1

print("Version 6 correct:", v6_correct)
print("Documents evaluated:", len(results))
print("Accuracy:", round(v6_correct / len(results) * 100, 2), "%")


# %%
# original cell 81
for r in results:
    doc_id = r["document"]
    expected = r["expected"]

    v5, _ = extract_invoice_number(
        ocr_records[doc_id]["pages"]
    )

    v6, _ = extract_invoice_number_v6(
        ocr_records[doc_id]["pages"]
    )

    expected_norm = [
        normalize_invoice_number(x) for x in expected
    ]

    v5_ok = normalize_invoice_number(v5) in expected_norm
    v6_ok = normalize_invoice_number(v6) in expected_norm

    if v5_ok and not v6_ok:
        print(
            doc_id,
            "| Expected:", expected,
            "| V5:", v5,
            "| V6:", v6
        )

# %%
# original cell 82
inspect_ids = [
    "fmcw0012", "ggmb0036", "hkcx0047",
    "hpnj0035", "hzpn0004", "ppnx0147",
    "qgng0129", "skpv0105", "thvd0030",
    "tjcv0027"
]

for doc_id in inspect_ids:
    print("\n==========", doc_id, "==========")

    for page in ocr_records[doc_id]["pages"]:
        print("-- Page", page["page"], "--")

        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            print(f"X={min(xs):.0f}, Y={min(ys):.0f} | {text}")

# %%
# original cell 83
def extract_invoice_number_v7(pages):
    value, page = extract_invoice_number(pages)

    if value is not None:
        return value, page

    return extract_invoice_number_v6(pages)


v7_correct = 0
v7_fallbacks = 0

for r in results:
    pages = ocr_records[r["document"]]["pages"]

    v5_value, _ = extract_invoice_number(pages)
    v7_value, _ = extract_invoice_number_v7(pages)

    if v5_value is None and v7_value is not None:
        v7_fallbacks += 1

    expected_norm = [
        normalize_invoice_number(x) for x in r["expected"]
    ]

    if normalize_invoice_number(v7_value) in expected_norm:
        v7_correct += 1

print("V7 correct:", v7_correct)
print("Documents evaluated:", len(results))
print("Accuracy:", round(v7_correct / len(results) * 100, 2), "%")
print("V6 fallbacks used:", v7_fallbacks)

# %%
# original cell 84
v5_correct = 0
v7_correct = 0
changed = []

for r in results:
    pages = ocr_records[r["document"]]["pages"]

    v5, _ = extract_invoice_number(pages)
    v7, _ = extract_invoice_number_v7(pages)

    expected = [
        normalize_invoice_number(x) for x in r["expected"]
    ]

    v5_ok = normalize_invoice_number(v5) in expected
    v7_ok = normalize_invoice_number(v7) in expected

    v5_correct += v5_ok
    v7_correct += v7_ok

    if v5 != v7:
        changed.append((r["document"], v5, v7))

print("V5 recalculated:", v5_correct)
print("V7 recalculated:", v7_correct)
print("Predictions changed:", len(changed))
print("First 10 changes:")

for item in changed[:10]:
    print(item)

# %%
# original cell 85
import inspect

print("=== V5 FUNCTION ===")
print(inspect.getsource(extract_invoice_number))

print("\n=== NORMALIZATION FUNCTION ===")
print(inspect.getsource(normalize_invoice_number))

print("\n=== V6 FUNCTION ===")
print(inspect.getsource(extract_invoice_number_v6))

print("\n=== RESULTS SAMPLE ===")
print(results[:3])

# %%
# original cell 86
stored_correct = sum(r["match"] for r in results)

fresh_v5_correct = 0
fresh_v7_correct = 0

for r in results:
    pages = ocr_records[r["document"]]["pages"]

    expected = [
        normalize_invoice_number(x) for x in r["expected"]
    ]

    v5, _ = extract_invoice_number(pages)
    v7, _ = extract_invoice_number_v7(pages)

    fresh_v5_correct += (
        normalize_invoice_number(v5) in expected
    )

    fresh_v7_correct += (
        normalize_invoice_number(v7) in expected
    )

print("Stored baseline:", stored_correct, "/ 190")
print("Fresh V5:", fresh_v5_correct, "/ 190")
print("Fresh V7:", fresh_v7_correct, "/ 190")

# %%
# original cell 87
for r in results:
    doc_id = r["document"]
    pages = ocr_records[doc_id]["pages"]

    v5, _ = extract_invoice_number(pages)

    if v5 is None:
        v7, page = extract_invoice_number_v7(pages)

        expected = [
            normalize_invoice_number(x)
            for x in r["expected"]
        ]

        correct = normalize_invoice_number(v7) in expected

        print(
            doc_id,
            "| Expected:", r["expected"],
            "| V7:", v7,
            "| Correct:", correct
        )

# %%
# original cell 88
inspect_ids = [
    "ggyv0040",
    "nggg0027",
    "qxgm0044",
    "trlw0028",
    "fqcm0034",
    "fydc0210",
    "krbj0062",
    "hmxd0060"
]

for doc_id in inspect_ids:
    print("\n==========", doc_id, "==========")

    for page in ocr_records[doc_id]["pages"]:
        for text, box in zip(page["texts"], page["boxes"]):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]

            print(f"X={min(xs):.0f}, Y={min(ys):.0f} | {text}")

# %%
# original cell 89
invoice_label_pattern_v8 = re.compile(
    r"\b(?:"
    r"INVOICE\s*(?:NUMBER|NO\.?|#)|"
    r"INV\.?\s*(?:NUMBER|NO\.?|#)|"
    r"INVOICE|"
    r"INVO[IY]CE|"
    r"NUMBER"
    r")\b",
    re.IGNORECASE
)

test_texts = [
    "INVOICE NUHBER",
    "Invoice: 00001502",
    "INV #: 140060",
    "INYOICE NO.",
    "INVOICE",
    "NUMBER",
    "INVOICE DATE",
    "PAYHENT DUE DATE"
]

for text in test_texts:
    match = invoice_label_pattern_v8.search(text)
    print(text, "->", match.group() if match else None)

# %%
# original cell 90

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


# Evaluate on the 190 annotated invoice-number documents
v9_correct = 0
v9_predictions = []

for r in results:
    doc_id = r["document"]
    pages = ocr_records[doc_id]["pages"]

    predicted, page_number = extract_invoice_number_v9(pages)

    expected = [
        normalize_invoice_number(x)
        for x in r["expected"]
    ]

    correct = normalize_invoice_number(predicted) in expected
    v9_correct += correct

    v9_predictions.append({
        "document": doc_id,
        "expected": r["expected"],
        "predicted": predicted,
        "page": page_number,
        "correct": correct
    })

print("V9 correct:", v9_correct)
print("Documents evaluated:", len(results))
print("Accuracy:", round(v9_correct / len(results) * 100, 2), "%")
print("Incorrect predictions:", len(results) - v9_correct)


# %%
# original cell 91
v9_errors = [
    r for r in v9_predictions
    if not r["correct"]
]

from collections import Counter

print("Total failures:", len(v9_errors))
print("\nExpected values:")
for r in v9_errors:
    print(r["document"], "| Expected:", r["expected"],
          "| Predicted:", r["predicted"])
