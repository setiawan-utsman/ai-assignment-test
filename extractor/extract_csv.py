import csv

def extract_text_from_csv(file_path):
    rows = []
    with open(file_path, newline="", encoding="utf-8") as f:
        for row in csv.reader(f):
            rows.append(" ".join(row))
    return "\n".join(rows)
