import argparse
import csv
import re
from pypdf import PdfReader

def extract(pdf, output):
    rows = []
    codes = set()
    pattern = r"^([A-Z0-9-]+)\s*\|\s*([^|]+?)\s*\|\s*(\d+[.,]\d{2})\s*EUR$"

    for page in PdfReader(pdf).pages:
        for line in (page.extract_text() or "").splitlines():
            if "|" not in line:
                continue

            match = re.fullmatch(pattern, line.strip())
            if not match:
                raise ValueError("Invalid row: " + line)

            code, description, price = match.groups()

            if code in codes:
                raise ValueError("Duplicate code: " + code)

            codes.add(code)

            if description.startswith(("=", "+", "-", "@")):
                description = "'" + description

            rows.append([code, description, price.replace(".", ",")])

    if not rows:
        raise ValueError("No valid rows")

    with open(output, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["Codice", "Descrizione", "Prezzo EUR"])
        writer.writerows(rows)

    return len(rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf")
    parser.add_argument("output")
    args = parser.parse_args()
    print("Righe estratte:", extract(args.pdf, args.output))
