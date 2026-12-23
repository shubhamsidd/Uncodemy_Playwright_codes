from playwright.sync_api import sync_playwright
with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.locator("//input[@name='username']").fill("Admin")
    page.locator("//input[@type='password']").fill("admin123")
    page.get_by_role("button",name="Login").click()
    page.wait_for_timeout(5000)

    page.screenshot(path="s1.png")

    page.go_back()
    page.wait_for_timeout(2000)

    page.go_forward()
    page.wait_for_timeout(2000)

    page.reload()
    page.wait_for_timeout(2000)
