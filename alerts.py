import time

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Alerts.html")
    page.once("dialog", lambda dialog: dialog.accept())

    page.locator("//button[@class='btn btn-danger']")
    page.locator("//a[@href='#CancelTab']").click()

    time.sleep(2)

    # page.once("dialog", lambda dialog: dialog.dismiss())
    page.locator("//button[@class='btn btn-primary']").click()

    page.locator("//a[@href='#Textbox']").click()
    page.once("dialog", lambda dialog: dialog.accept("Abc"))
    page.locator("//button[@class='btn btn-info']").click()

    page.wait_for_timeout(2000)