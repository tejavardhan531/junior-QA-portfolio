"""
Project 5: CSV data validation and boundary checks.
Uses only Python standard library.
Run: python main.py
"""
import csv
from pathlib import Path

SAMPLE_DATA = [
    ["order_id", "email", "quantity", "unit_price"],
    ["1001", "asha@example.com", "1", "250.00"],
    ["1002", "bala@example.com", "3", "99.50"],
    ["1002", "duplicate@example.com", "2", "10.00"],
    ["1004", "bad-email", "0", "50.00"],
    ["1005", "chitra@example.com", "101", "-5.00"],
    ["", "missingid@example.com", "2", "15.00"],
]

def create_sample_file(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(SAMPLE_DATA)

def validate(path):
    seen_ids = set()
    issues = []
    total_rows = 0

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"order_id", "email", "quantity", "unit_price"}
        if not required.issubset(set(reader.fieldnames or [])):
            print("FAIL: CSV is missing required columns.")
            return

        for line_no, row in enumerate(reader, start=2):
            total_rows += 1
            order_id = row["order_id"].strip()
            email = row["email"].strip()
            try:
                quantity = int(row["quantity"])
            except ValueError:
                quantity = None
            try:
                price = float(row["unit_price"])
            except ValueError:
                price = None

            if not order_id:
                issues.append((line_no, "Missing order_id"))
            elif order_id in seen_ids:
                issues.append((line_no, f"Duplicate order_id: {order_id}"))
            else:
                seen_ids.add(order_id)

            if "@" not in email or "." not in email.split("@")[-1]:
                issues.append((line_no, "Invalid email format"))
            if quantity is None or not 1 <= quantity <= 100:
                issues.append((line_no, "Quantity must be an integer from 1 to 100"))
            if price is None or price < 0:
                issues.append((line_no, "Unit price must be a number >= 0"))

    print(f"Rows checked: {total_rows}")
    if issues:
        print(f"Issues found: {len(issues)}")
        for line_no, message in issues:
            print(f"Line {line_no}: {message}")
    else:
        print("No data issues found.")

    print("\nBoundary checks for quantity:")
    for value in [0, 1, 100, 101]:
        print(f"quantity={value}: {'VALID' if 1 <= value <= 100 else 'INVALID'}")

def main():
    filename = Path("sample_orders.csv")
    if not filename.exists():
        create_sample_file(filename)
        print(f"Created sample input: {filename}")
    validate(filename)

if __name__ == "__main__":
    main()
