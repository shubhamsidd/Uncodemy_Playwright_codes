from playwright.sync_api import sync_playwright
with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.uncodemy.com")

    cat = page.locator('//button[@id="homeCategoriesBtn"]')
    
    fsd = page.locator('//button[text()="Full Stack Development"]')
    
    # ds = page.locator("//a[text()='Data Science']")
    # st = page.locator("(//a[text()='Software Testing'])[1]")
    # ct = page.locator("//a[contains(text(),'Cloud Tools')]")
    # dm = page.locator("(//a[text()='Digital Marketing'])[1]")
    # jt = page.locator("//a[.='Java Technology+']")
    # ns = page.locator("//a[.='Network & Security']")
    # pl = page.locator("//a[.='Programming Language']")
    # cad = page.locator("//a[text()='CAD Training']")
    # gd = page.locator("(//a[contains(text(),'Graphic Designing')])[1]")

    # option_all = [fsd,ds,st,ct,dm,jt,ns,pl,cad,gd]
    # for i in option_all:
    #     i.hover()
    #     page.wait_for_timeout(5000)


    fsd1 = page.locator('(//a[@href="/course/full-stack-with-nodejs-training-course-in-noida"])[1]')
    fsd2 = page.locator('(//a[@href="/course/python-full-stack-training-course-in-noida"])[1]')
    fsd3 = page.locator(('//a[contains(.,"Java Full Stack Using React")]'))
    fsd4 = page.locator("//a[.='Web Designing']")
    fsd5 = page.locator("//a[contains(text(),'Web Development')]")
    fsd6 = page.locator("//a[@href='/course/frontend-development-training-course-in-noida']")
    fsd7 = page.locator("(//a[@href='/course/angular-training-course-in-noida'])[1]")
    fsd8 = page.locator("(//a[@href='/course/react-js-training-course-in-noida'])[1]")
    fsd9 = page.locator("//a[@href='/course/data-structure-and-algorithm-training-course-in-noida']")
    fsd10 = page.locator("(//a[@href='/course/mean-stack-development-training-course-in-noida'])[1]")
    fsd11 = page.locator("(//a[@href='/course/mern-stack-development-training-course-in-noida'])[1]")

    fsd_alloption = [fsd1, fsd2, fsd3, fsd4, fsd5, fsd6, fsd7, fsd8, fsd9, fsd10, fsd11]
    for j in fsd_alloption:
        cat.hover()
        page.wait_for_timeout(1000)
        fsd.hover()
        page.wait_for_timeout(1000)
        j.click()
        page.wait_for_timeout(2000)
        page.go_back()



    page.wait_for_timeout(5000)