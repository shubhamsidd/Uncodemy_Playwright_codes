from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.tranktechnologies.com/")

    # Verticals_Navigation
    vertical_tab = page.locator('(//a[text()="Verticals"])[1]')
    
    # Trading
    vertical_trading = page.locator('//strong[text()="Trading"]')
    vertical_stock = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-mobile-app-development-company"])[1]')
    algo_trading   = page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
    paper_trading  = page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
    cus_trading    = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
    cfd_trading    = page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
    web_trading    = page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')
    app_trading    = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')

    trading_list = [vertical_stock, algo_trading, paper_trading, cus_trading, cfd_trading, web_trading, app_trading]
    for i in trading_list:
        vertical_tab.hover()
        page.wait_for_timeout(1000)
        vertical_trading.hover()
        page.wait_for_timeout(1000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()


    # Retail and Ecommerce
    vertical_retail = page.locator('//strong[text()="Retail and Ecommerce"]')
    retail_ecomerce = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
    retail_ecommerce_app = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')

    retail_list = [retail_ecomerce, retail_ecommerce_app]
    for i in retail_list:
        vertical_tab.hover()
        page.wait_for_timeout(1000)
        vertical_retail.hover()
        page.wait_for_timeout(1000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()
   
    # Healthcare
    Vertical_healthcare = page.locator('//strong[text()="Healthcare"]')
    healthcare_diet = page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
    healthcare_tracking_app = page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')

    healthcare_list = [healthcare_diet, healthcare_tracking_app]
    for i in healthcare_list:
        vertical_tab.hover()
        page.wait_for_timeout(1000)
        Vertical_healthcare.hover()
        page.wait_for_timeout(1000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()

    # Fintech
    Vertical_Fintech = page.locator('//strong[text()="Fintech"]')
    Fintech_pos_software_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
    Fintech_crypto = page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')

    fintech_list = [Fintech_pos_software_dev, Fintech_crypto]
    for i in fintech_list:
        vertical_tab.hover()
        page.wait_for_timeout(1000)
        Vertical_Fintech.hover()
        page.wait_for_timeout(1000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()

    # Custom Apps
    Vertical_custome_app = page.locator('//strong[text()="Custom App"]')
    custome_app_desk_app_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
    custome_CRM_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]')
    cutome_HRM_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
    custome_ERP_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
    custome_Travel = page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]')
    custome_eLearning = page.locator("(//a[@href='https://www.tranktechnologies.com/e-learning-mobile-app-development-company'])[1]")
    custome_dating_app = page.locator("(//a[@href='https://www.tranktechnologies.com/dating-app-development-company'])[1]")
    custome_Real_estate = page.locator('(//a[@href="https://www.tranktechnologies.com/real-estate-mobile-app-development-company"])[1]')
    custome_CRM_usa = page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')

    custome_list = [custome_app_desk_app_dev, custome_CRM_dev, cutome_HRM_dev, custome_ERP_dev, custome_Travel, custome_eLearning, custome_dating_app, custome_Real_estate, custome_CRM_usa]
    for i in custome_list:
        vertical_tab.hover()
        page.wait_for_timeout(1000)
        Vertical_custome_app.hover()
        page.wait_for_timeout(1000) 
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()

    browser.close()