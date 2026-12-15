"""
Project 2: Web UI automation using Playwright.
Install: pip install playwright
Then: playwright install chromium
Run: python main.py
"""
from playwright.sync_api import sync_playwright, expect

URL = "https://demo.playwright.dev/todomvc/"

def run_ui_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(URL, wait_until="domcontentloaded")

        title = page.locator("text=todos")
        expect(title).to_be_visible()

        todo = page.get_by_placeholder("What needs to be done?")
        expect(todo).to_be_visible()

        todo.fill("Learn QA testing")
        todo.press("Enter")
        expect(page.get_by_text("Learn QA testing")).to_be_visible()

        todo.fill("Build a portfolio")
        todo.press("Enter")
        expect(page.get_by_text("Build a portfolio")).to_be_visible()

        items = page.locator(".todo-list li")
        assert items.count() == 2, f"Expected 2 todos, found {items.count()}"

        # Mark the first item complete.
        items.nth(0).locator("input.toggle").check()
        expect(items.nth(0)).to_have_class("completed")

        # Delete the second item.
        items.nth(1).hover()
        items.nth(1).locator("button.destroy").click()
        assert page.locator(".todo-list li").count() == 1

        print("PASS: page loaded")
        print("PASS: todo item can be added")
        print("PASS: multiple items can be added")
        print("PASS: item can be marked complete")
        print("PASS: item can be deleted")
        print("UI TEST RESULT: 5 checks passed")

        browser.close()

if __name__ == "__main__":
    run_ui_tests()
