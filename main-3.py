"""
Project 4: AI-style test case generator (offline, rule-based).
No AI account, API key, or paid service required.
It uses templates and QA heuristics; it is NOT a real LLM.
Run: python main.py
"""

def generate_cases(feature, field_name):
    feature = feature.strip().title()
    field_name = field_name.strip() or "input"
    cases = [
        ("Positive", f"Enter valid {field_name} and submit", "System accepts valid input"),
        ("Negative", f"Leave {field_name} empty and submit", "Required-field validation appears"),
        ("Boundary", f"Enter the minimum allowed {field_name} length", "System handles minimum boundary correctly"),
        ("Boundary", f"Enter one character below the minimum {field_name} length", "System rejects or explains invalid length"),
        ("Boundary", f"Enter the maximum allowed {field_name} length", "System handles maximum boundary correctly"),
        ("Invalid", f"Enter special characters in {field_name}", "System validates or safely handles special characters"),
        ("Usability", f"Use keyboard only to complete {feature}", "Controls can be reached and used by keyboard"),
        ("Error handling", f"Submit {field_name} while network is unavailable", "Clear error or retry guidance is shown"),
    ]
    print(f"\nGenerated QA ideas for: {feature}")
    print("-" * 76)
    for i, (kind, steps, expected) in enumerate(cases, 1):
        print(f"TC{i:02d} [{kind}]")
        print(f"  Steps: {steps}")
        print(f"  Expected: {expected}\n")
    print("Review and edit these ideas against the real product requirements.")

def main():
    print("OFFLINE QA TEST-CASE IDEA GENERATOR")
    feature = input("Feature name (e.g. Registration): ")
    field_name = input("Main field (e.g. email): ")
    if not feature.strip():
        print("Feature name is required.")
        return
    generate_cases(feature, field_name)

if __name__ == "__main__":
    main()
