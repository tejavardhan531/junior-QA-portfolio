"""
Project 3: API smoke tests using only Python standard library.
Target: JSONPlaceholder public demo API.
Run: python main.py
"""
import json
import urllib.request
import urllib.error

BASE_URL = "https://jsonplaceholder.typicode.com"

def request_json(path):
    url = BASE_URL + path
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as response:
        status = response.status
        body = response.read().decode("utf-8")
        return status, json.loads(body)

def check(name, condition, detail=""):
    if condition:
        print(f"PASS: {name}")
        return True
    print(f"FAIL: {name} {detail}")
    return False

def main():
    results = []

    try:
        status, posts = request_json("/posts")
        results.append(check("GET /posts returns HTTP 200", status == 200, f"(status={status})"))
        results.append(check("Posts response is a non-empty list", isinstance(posts, list) and len(posts) > 0))
        results.append(check("Post has expected fields", all(k in posts[0] for k in ("userId", "id", "title", "body"))))

        status, post = request_json("/posts/1")
        results.append(check("GET /posts/1 returns HTTP 200", status == 200))
        results.append(check("Post ID is 1", post.get("id") == 1, f"(id={post.get('id')})"))

        status, comments = request_json("/posts/1/comments")
        results.append(check("Comments endpoint returns HTTP 200", status == 200))
        results.append(check("Comments belong to post 1", isinstance(comments, list) and all(c.get("postId") == 1 for c in comments)))

    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"API test could not complete: {exc}")
        print("Check internet access and retry.")
        return

    passed = sum(results)
    total = len(results)
    print(f"\nAPI TEST SUMMARY: {passed}/{total} checks passed")

if __name__ == "__main__":
    main()
