from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")
    page.wait_for_selector("body")
    score = page.locator("body").inner_text()
    print(score)
    page.screenshot(path="score.png")
    browser.close()