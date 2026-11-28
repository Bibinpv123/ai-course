"""
make_receipts_csv.py
Reads every receipt PDF in the "receipts" folder and writes receipts.csv
with three columns: date, shop, amount.

How to run (from the ai-project folder, in Terminal):
    python3 make_receipts_csv.py

One-time setup (only the first time):
    pip3 install pypdf
"""

import csv
import re
from pathlib import Path

from pypdf import PdfReader

# The folder this script lives in, so it works no matter where you run it from
HERE = Path(__file__).resolve().parent
RECEIPTS_FOLDER = HERE / "receipts"
OUTPUT_FILE = HERE / "receipts.csv"

IMAGE_TYPES = {".jpg", ".jpeg", ".png", ".heic", ".webp"}
MONEY = re.compile(r"\d[\d,]*\.\d{2}")  # e.g. 1,410.15


def read_pdf_text(pdf_path):
    """Get all the text out of a PDF."""
    reader = PdfReader(pdf_path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def find_shop(lines):
    """The shop name is the first real line at the top (skipping the SAMPLE watermark)."""
    for line in lines:
        clean = line.strip()
        if clean and clean.upper() != "SAMPLE":
            return clean
    return ""


def find_date(text):
    """Find the date and always write it as YYYY-MM-DD.
    Understands 'Date: 2026-11-21' and Indian-style 'Date: 28/11/2026' (day first)."""
    match = re.search(r"Date:\s*(\d{4})-(\d{2})-(\d{2})", text)
    if match:
        year, month, day = match.groups()
        return f"{year}-{month}-{day}"
    match = re.search(r"Date:\s*(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", text)
    if match:
        day, month, year = match.groups()
        return f"{year}-{int(month):02d}-{int(day):02d}"
    return ""


def find_total(text):
    """Find the line that starts with TOTAL (not Subtotal) and take the first amount after it."""
    match = re.search(r"^\s*TOTAL\b.*", text, re.MULTILINE | re.IGNORECASE)
    if not match:
        return ""
    after_total = text[match.start():]
    amount = MONEY.search(after_total)
    return amount.group(0).replace(",", "") if amount else ""


def main():
    rows = []
    skipped_images = []
    problems = []

    for file in sorted(RECEIPTS_FOLDER.iterdir()):
        if file.suffix.lower() == ".pdf":
            text = read_pdf_text(file)
            lines = text.splitlines()
            row = {
                "date": find_date(text),
                "shop": find_shop(lines),
                "amount": find_total(text),
            }
            rows.append(row)
            if not all(row.values()):
                problems.append(file.name)
            print(f"Read {file.name}: {row['date']} | {row['shop']} | {row['amount']}")
        elif file.suffix.lower() in IMAGE_TYPES:
            skipped_images.append(file.name)

    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "shop", "amount"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nSaved {len(rows)} receipts to {OUTPUT_FILE.name}")
    if problems:
        print("Check these by hand, something was missing:", ", ".join(problems))
    if skipped_images:
        print("Skipped photos (this script reads PDFs only):", ", ".join(skipped_images))


if __name__ == "__main__":
    main()
