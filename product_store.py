from playwright.sync_api import sync_playwright
with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demoblaze.com/")

    page.get_by_role("link", name="Log in").click()
    page.locator("//input[@id='loginusername']").fill("vikuvrma")
    page.locator("//input[@id='loginpassword']").fill("12345678")
    page.get_by_role("button", name="Log in").click()

    page.locator("(//a[@href='prod.html?idp_=1'])[2]").click()
    #alert handle
    page.once("dialog", lambda dialog: dialog.accept())
    page.get_by_role("link", name="Add to cart").click()

    page.locator("//a[.='Cart']").click()
    page.locator("//button[@class='btn btn-success']").click()
    page.wait_for_timeout(1000)
    page.locator("//input[@id='name']").fill("Shubham")
    page.locator("//input[@id='country']").fill("India")
    page.locator("//input[@id='city']").fill("Gurugram")
    page.locator("//input[@id='card']").fill("1234567897845896")
    page.locator("//input[@id='month']").fill("August")
    page.locator("//input[@id='year']").fill("2026")
    page.get_by_role("button", name="Purchase").click()
    page.locator("//button[.='OK']").click()
    # page.wait_for_timeout(2000)
    # page.get_by_role("link", name="Log out").click()

    
    page.wait_for_timeout(1000)