# Invoice OCR Extraction – Team Guide

## Overview

This project extracts structured data from invoice images using OCR (Tesseract) and Python.

It processes invoices with a **fixed layout template** and outputs clean data into:

* `output.csv`
* `output.xlsx`

The solution uses **label-based extraction and text parsing**, avoiding hardcoded coordinates so it generalizes across similar invoice formats.

----------------------------------------------------------------------------------------------------------------------------------

## Objective

Extract the following fields from invoice images:

* Seller Name
* Seller Tax ID
* Client Name
* Client Tax ID
* Invoice Number
* Invoice Date
* Net Worth
* VAT
* Gross Worth

----------------------------------------------------------------------------------------------------------------------------------

## Dataset

Source:
 High Quality Invoice Images for OCR

### Required Images

Only process:

batch1-0031 → batch1-0081 (Total: 51 images)

----------------------------------------------------------------------------------------------------------------------------------

## Project Structure

OCR/
├── ocr.py
├── selected_images/
│   ├── batch1-0031.jpg
│   ├── ...
│   └── batch1-0081.jpg
├── output.csv
└── output.xlsx

----------------------------------------------------------------------------------------------------------------------------------

## Tech Stack

* Python 3.x
* OpenCV (image preprocessing)
* Tesseract OCR
* Pandas
* Regex
* Tabulate

----------------------------------------------------------------------------------------------------------------------------------

## Setup Instructions

### 1. Install Dependencies

pip install opencv-python pandas pytesseract pillow tabulate openpyxl

----------------------------------------------------------------------------------------------------------------------------------

### 2. Install Tesseract OCR

Download from:
Tesseract OCR

Default install path:

C:\Program Files\Tesseract-OCR\tesseract.exe

----------------------------------------------------------------------------------------------------------------------------------

### 3. Configure Script

Update paths in `ocr.py`:

python

INPUT_DIR = r"C:\path\to\selected_images"
OUTPUT_CSV = r"C:\path\to\output\output.csv"
OUTPUT_EXCEL = r"C:\path\to\output\output.xlsx"

----------------------------------------------------------------------------------------------------------------------------------

## Execution

Run the script:

* python ocr.py

----------------------------------------------------------------------------------------------------------------------------------

## Output

### Files Generated

| File          | Description                             |
| ------------- | --------------------------------------- |
| `output.csv`  | Raw extracted data                      |
| `output.xlsx` | Tabular format (recommended for review) |

----------------------------------------------------------------------------------------------------------------------------------

### Sample Output

csv
file_name,Seller Name,Client Name,Invoice Number,Invoice Date,Net Worth,VAT,Gross Worth
batch1-0031.jpg,Garrett Gonzales and Hurley,Holloway Stanton and Dunn,20434959,12/20/2011,26.97,2.70,29.67

----------------------------------------------------------------------------------------------------------------------------------

##  Approach

1. **Image Preprocessing**

   * Grayscale conversion
   * Resizing for clarity
   * Thresholding for better OCR

2. **OCR Extraction**

   * Extract text using Tesseract

3. **Parsing Logic**

   * Identify labels (Invoice No, Date, Total)
   * Extract values using regex

4. **Data Structuring**

   * Store results in DataFrame
   * Export to CSV & Excel

----------------------------------------------------------------------------------------------------------------------------------

## Known Limitations

* OCR accuracy depends on image quality
* Minor variations in invoice layout may affect extraction
* Some fields may be partially extracted due to OCR noise

----------------------------------------------------------------------------------------------------------------------------------

## Future Enhancements

* Use AI-based document models (LayoutLM / Donut)
* Integrate cloud OCR (Azure Form Recognizer / Google Document AI)
* Add validation and confidence scoring
* Improve seller/client block detection

----------------------------------------------------------------------------------------------------------------------------------

## Key Highlights

* No hardcoded coordinates
* Works on structured invoice templates
* Scalable and reusable approach
* Automated output generation

----------------------------------------------------------------------------------------------------------------------------------

## Usage for Team

* Ensure dataset is downloaded locally
* Place images in `selected_images` folder
* Update paths before running
* Use Excel output for validation

----------------------------------------------------------------------------------------------------------------------------------

## Notes

* Tesseract must be installed and configured correctly
* Paths must exist before execution
* Kaggle URLs cannot be used directly (must download dataset locally)
