# Project 3 — API Smoke Testing

## Goal
Send GET requests to the public JSONPlaceholder demo API and validate status codes, JSON structure, and returned values.

## Skills demonstrated
API testing, HTTP GET, status codes, JSON parsing, response validation, Python standard library.

## Requirements
- Python 3.9+
- Internet connection
- No third-party package, API key, or payment.

## Run it
1. Save the code as `main.py`.
2. Open terminal in the project folder.
3. Run: `python main.py`

## Step-by-step
1. The script sends GET `/posts`.
2. It checks HTTP 200 and confirms the response is a non-empty list.
3. It checks that a post contains expected JSON fields.
4. It requests `/posts/1` and validates its ID.
5. It requests comments for post 1 and validates their `postId`.
6. It prints a pass/fail summary.

## Evidence to upload
- Terminal screenshot with the API test summary.
- A short API test table: endpoint, expected status, actual status, result.
- Optional screenshot of a response in Postman.

## Notes
This is a smoke-test example against a public demo API. Public demo services can change or become temporarily unavailable. Never send private data to a demo API.
