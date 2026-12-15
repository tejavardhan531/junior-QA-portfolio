# Project 5 — CSV Data Validation Testing

## Goal
Validate sample order data for missing IDs, duplicate IDs, email format, quantity boundaries, and negative prices.

## Skills demonstrated
Data-driven testing, test data validation, boundary-value analysis, CSV, Python, defect identification.

## Requirements
- Python 3.9+
- No third-party packages, API keys, or payment.

## Run it
1. Save code as `main.py`.
2. Run: `python main.py`.
3. The script creates `sample_orders.csv` automatically if it does not exist.
4. It checks each row and prints data-quality issues and boundary results.

## Step-by-step
1. Run the script once to create sample CSV data.
2. Observe the detected duplicate order ID.
3. Observe missing ID and invalid email findings.
4. Observe quantity and price validation findings.
5. Edit `sample_orders.csv` and run again to verify how valid and invalid records are handled.

## Evidence to upload
- Terminal screenshot showing detected issues.
- `sample_orders.csv`.
- A short test report with total rows checked and issue categories.

## Portfolio note
The sample data is fictional. This project demonstrates validation logic; it does not prove experience with a real customer database.
