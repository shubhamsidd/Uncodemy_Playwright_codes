from playwright.sync_api import sync_playwright
with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demoqa.llq.vn/automation-practice-form")
    page.get_by_placeholder("First Name").fill("Shubham")
    page.get_by_placeholder("Last Name").fill("Shubham")
    page.locator("//input[@id='userEmail']").fill("jhjjhf@gmail.com")
    page.locator("//label[@for='gender-radio-1']").click()
    page.get_by_placeholder("Mobile Number").fill("7782884900")
    page.locator("//label[@for='hobbies-checkbox-3']").click()

    
    page.wait_for_timeout(2000)

