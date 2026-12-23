from playwright.sync_api import sync_playwright
with sync_playwright()as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.globalsqa.com/demo-site/draganddrop/#google_vignette")
    frm = page.frame_locator("(//iframe[contains(@class,'demo-frame')])[1]")
    trash = frm.locator("//div[@id='trash']")

    l1 = frm.locator("//img[@alt='The peaks of High Tatras']")
    l2 = frm.locator("//img[@src='images/high_tatras2_min.jpg']")
    l3 = frm.locator("//img[@alt='Planning the ascent']")
    l4 = frm.locator("//img[@alt='On top of Kozi kopka']")

    img_list = [l1, l2, l3, l4]
    for i in img_list:
        i.drag_to(trash)
    page.wait_for_timeout(4000)