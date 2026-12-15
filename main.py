"""
Project 1: Manual Test Case & Bug Report Toolkit
Run: python main.py
Uses only Python standard library.
"""
import csv
from datetime import datetime

TEST_CASES = [
    ["TC001", "Login", "Enter valid username and password", "User reaches dashboard", "High"],
    ["TC002", "Login", "Enter valid username and wrong password", "Error message is displayed", "High"],
    ["TC003", "Login", "Submit with empty username and password", "Required-field messages appear", "Medium"],
    ["TC004", "Search", "Search for an existing product", "Matching products are displayed", "Medium"],
    ["TC005", "Search", "Search using a term with no results", "No-results message is displayed", "Low"],
    ["TC006", "Cart", "Add an available product to cart", "Cart count increases by one", "High"],
    ["TC007", "Cart", "Set product quantity to zero", "System prevents invalid quantity", "Medium"],
]

def show_cases():
    print("\nTEST CASES")
    print("-" * 86)
    for tc in TEST_CASES:
        print(f"{tc[0]} | {tc[1]} | {tc[2]} | Expected: {tc[3]} | Priority: {tc[4]}")

def export_cases():
    filename = "test_cases.csv"
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Test Case ID", "Feature", "Steps", "Expected Result", "Priority"])
        writer.writerows(TEST_CASES)
    print(f"Saved {filename}")

def create_bug():
    print("\nCREATE A BUG REPORT")
    title = input("Bug title: ").strip()
    steps = input("Steps to reproduce: ").strip()
    expected = input("Expected result: ").strip()
    actual = input("Actual result: ").strip()
    severity = input("Severity (Critical/High/Medium/Low): ").strip().title()
    if not all([title, steps, expected, actual]):
        print("Please complete all required fields.")
        return
    bug_id = "BUG-" + datetime.now().strftime("%Y%m%d-%H%M%S")
    report = (
        f"Bug ID: {bug_id}\nTitle: {title}\nSteps: {steps}\n"
        f"Expected: {expected}\nActual: {actual}\nSeverity: {severity}\n"
        f"Reported: {datetime.now().isoformat(timespec='seconds')}\n"
    )
    filename = f"{bug_id}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"Bug report saved as {filename}")

def main():
    while True:
        print("\n1. View sample test cases\n2. Export test cases to CSV\n3. Create a bug report\n4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            show_cases()
        elif choice == "2":
            export_cases()
        elif choice == "3":
            create_bug()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Select 1-4.")

if __name__ == "__main__":
    main()
