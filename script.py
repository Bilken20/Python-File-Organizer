import os
import shutil
from datetime import datetime

SOURCE = "C:/Users/LawFirm/Documents"  # Folder containing the files

CATEGORIES = {
    "Contracts":        [".docx", ".doc"],
    "Evidence":         [".jpg", ".jpeg", ".png"],
    "Filings":          [".pdf"],
    "Correspondence":   [".txt", ".eml"],
    "Other":            []
}

for filename in os.listdir(SOURCE):

    original_path = os.path.join(SOURCE, filename)

    # Skip folders
    if os.path.isdir(original_path):
        continue

    ext = os.path.splitext(filename)[1].lower()
    dest_folder = "Other"

    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            dest_folder = category
            break

    dest = os.path.join(SOURCE, dest_folder)
    os.makedirs(dest, exist_ok=True)

    destination_path = os.path.join(dest, filename)

    # Move the file
    shutil.move(original_path, destination_path)

    # Record the movement timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Write movement details to the log file
    with open("sort_log.txt", "a") as log_file:
        log_file.write(
            f"{timestamp} | {original_path} -> {destination_path}\n"
        )

    print(f"Moved {filename} -> {dest_folder}/")

print("\nFile organization completed!")
