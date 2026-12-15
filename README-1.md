# Project 2 — Web UI Automation with Playwright

## Goal
Automate basic user actions on the public Playwright Todo demo: open page, add tasks, mark a task complete, and delete a task.

## Skills demonstrated
Browser automation, locators, assertions, UI functional testing, Python, Playwright.

## Requirements
- Python 3.9+
- Internet connection for the public demo website and browser installation.
- Free Playwright package.

## Install and run
1. Save code as `main.py`.
2. Install package: `pip install playwright`
3. Install Chromium: `playwright install chromium`
4. Run: `python main.py`

## Step-by-step
1. Script opens the public Todo demo.
2. It checks that the page title and input field are visible.
3. It adds two tasks.
4. It verifies both tasks appear.
5. It marks the first task complete.
6. It deletes the second task.
7. It prints PASS messages for each check.

## Evidence to upload
- Terminal screenshot showing all PASS messages.
- Screenshot of the demo page after test execution, if desired.
- A short test summary listing the 5 checks.

## Troubleshooting
- If browser launch fails, run `playwright install chromium` again.
- If the demo website is unavailable, retry later; this project depends on a public website.
- Do not run this against a website unless you have permission.

## Portfolio note
This is a demo-site automation exercise, not proof of testing a commercial production application.
