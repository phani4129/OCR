import os
import re
import glob
import cv2
import pandas as pd
import pytesseract
from tabulate import tabulate

# Tesseract path (change if needed)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# INPUT & OUTPUT PATHS
INPUT_DIR = r"C:\Users\PhaniMellacheruvuSID\Downloads\OCR\selected_images"
OUTPUT_CSV = r"C:\Users\PhaniMellacheruvuSID\Downloads\OCR\output.csv"
OUTPUT_EXCEL = r"C:\Users\PhaniMellacheruvuSID\Downloads\OCR\output.xlsx"

FIELDS = [
    "file_name",
    "Seller Name",
    "Seller Tax ID",
    "Client Name",
    "Client Tax ID",
    "Invoice Number",
    "Invoice Date",
    "Net Worth",
    "VAT",
    "Gross Worth"
]

def clean(text):
    return re.sub(r"\s+", " ", str(text)).strip()

def preprocess(img_path):
    img = cv2.imread(img_path)

    if img is None:
        raise Exception(f"Cannot read image: {img_path}")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    gray = cv2.threshold(
        gray, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return gray

def get_text(img_path):
    img = preprocess(img_path)

    text = pytesseract.image_to_string(
        img,
        config="--oem 3 --psm 6"
    )

    lines = [clean(l) for l in text.split("\n") if clean(l)]
    return lines, "\n".join(lines)

def extract_invoice_number(text):
    patterns = [
        r"Invoice\s*no\s*[:\-]?\s*([0-9]+)",
        r"Invoice\s*number\s*[:\-]?\s*([0-9]+)"
    ]

    for p in patterns:
        m = re.search(p, text, re.IGNORECASE)
        if m:
            return m.group(1)

    return ""

def extract_date(text):
    m = re.search(r"\d{1,2}/\d{1,2}/\d{4}", text)
    return m.group() if m else ""

def extract_seller_client(lines):
    seller_name = ""
    seller_tax = ""
    client_name = ""
    client_tax = ""

    for i, line in enumerate(lines):
        low = line.lower()

        if "seller" in low:
            for j in range(i+1, i+6):
                if j >= len(lines):
                    break

                l = lines[j]

                if not seller_name and "tax" not in l.lower():
                    seller_name = l

                tax = re.search(r"Tax\s*Id\s*[:\-]?\s*([0-9\-]+)", l, re.I)
                if tax:
                    seller_tax = tax.group(1)

        if "client" in low:
            for j in range(i+1, i+6):
                if j >= len(lines):
                    break

                l = lines[j]

                if not client_name and "tax" not in l.lower():
                    client_name = l

                tax = re.search(r"Tax\s*Id\s*[:\-]?\s*([0-9\-]+)", l, re.I)
                if tax:
                    client_tax = tax.group(1)

    return seller_name, seller_tax, client_name, client_tax

def extract_summary(lines):
    net = vat = gross = ""

    for line in lines:
        if "total" in line.lower():
            nums = re.findall(r"\d+[,.]\d{2}", line)

            if len(nums) >= 3:
                net = nums[-3].replace(",", ".")
                vat = nums[-2].replace(",", ".")
                gross = nums[-1].replace(",", ".")
                break

    return net, vat, gross

def extract_invoice(img_path):
    lines, text = get_text(img_path)

    row = {f: "" for f in FIELDS}
    row["file_name"] = os.path.basename(img_path)

    row["Invoice Number"] = extract_invoice_number(text)
    row["Invoice Date"] = extract_date(text)

    s_name, s_tax, c_name, c_tax = extract_seller_client(lines)

    row["Seller Name"] = s_name
    row["Seller Tax ID"] = s_tax
    row["Client Name"] = c_name
    row["Client Tax ID"] = c_tax

    net, vat, gross = extract_summary(lines)

    row["Net Worth"] = net
    row["VAT"] = vat
    row["Gross Worth"] = gross

    return row

def main():
    os.makedirs(os.path.dirname(OUTPUT_CSV), exist_ok=True)

    images = []
    for ext in ["*.jpg", "*.png", "*.jpeg"]:
        images.extend(glob.glob(os.path.join(INPUT_DIR, ext)))

    print("Total images found:", len(images))

    selected = []

    for img in images:
        name = os.path.basename(img)
        m = re.search(r"batch1[-_](\d+)", name)

        if m:
            num = int(m.group(1))
            if 31 <= num <= 81:
                selected.append(img)

    print("Selected images:", len(selected))

    rows = []

    for img in sorted(selected):
        print("Processing:", os.path.basename(img))
        rows.append(extract_invoice(img))

    df = pd.DataFrame(rows, columns=FIELDS)

    # Save CSV
    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")

    # Save Excel
    df.to_excel(OUTPUT_EXCEL, index=False)

    # Print table
    print("\n📊 Final Output:\n")
    print(tabulate(df, headers='keys', tablefmt='grid'))

    print("\nSaved CSV:", OUTPUT_CSV)
    print("Saved Excel:", OUTPUT_EXCEL)

if __name__ == "__main__":
    main()