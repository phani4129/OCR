import os
import re
import shutil
import kagglehub

# Download full Kaggle dataset
dataset_path = kagglehub.dataset_download(
    "osamahosamabdellatif/high-quality-invoice-images-for-ocr"
)

print("Dataset downloaded at:", dataset_path)

# Source folder inside downloaded dataset
source_folder = os.path.join(dataset_path, "batch_1", "batch_1", "batch1_1")

# Destination folder in your local OCR folder
destination_folder = r"C:\Users\PhaniMellacheruvuSID\Downloads\OCR\selected_images"

os.makedirs(destination_folder, exist_ok=True)

count = 0

for file in os.listdir(source_folder):
    match = re.search(r"batch1[-_](\d+)", file)

    if match:
        number = int(match.group(1))

        if 31 <= number <= 81:
            src = os.path.join(source_folder, file)
            dst = os.path.join(destination_folder, file)
            shutil.copy2(src, dst)
            count += 1
            print("Copied:", file)

print("Total images copied:", count)
print("Saved images at:", destination_folder)