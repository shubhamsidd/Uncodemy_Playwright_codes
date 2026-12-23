from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless = False)
    page = browser.new_page()

    # page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # page.get_by_placeholder("Username").fill("Admin")
    # page.get_by_placeholder("Password").fill("admin123")
    # page.get_by_role("button", name="Login").click()
    # page.wait_for_timeout(5000)

    page.goto("https://demo.automationtesting.in/Register.html")
    page.locator("//input[@ng-model='FirstName']").fill("Shubham")
    page.get_by_placeholder("Last Name").fill("Siddharth")
    page.locator("//textarea").fill("India")
    page.locator("//input[@class='form-control ng-pristine ng-untouched ng-valid-email ng-invalid ng-invalid-required']").fill("abc@gmail.com")
    page.wait_for_timeout(2000)

    select_country = page.locator("//span[@role='combobox']").click()
    search_bar = page.locator("//input[@type='search']")
    search_bar.fill("India")
    search_bar.press("Enter")

    mul_select = page.locator("//div[@id='msdd']").click()
    hindi_lan = page.locator("//a[text()='Hindi']")
    korean_lan = page.locator("//a[text()='Korean']")
    polish_lan = page.locator("//a[text()='Polish']")

    select_lan = [hindi_lan, korean_lan, polish_lan]
    for i in select_lan:
        i.click()
        page.wait_for_timeout(1000)

    page.wait_for_timeout(2000)