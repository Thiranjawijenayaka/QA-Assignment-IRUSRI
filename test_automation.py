from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    # Launch browser
    browser = p.chromium.launch(headless=False)

    # Open new page
    page = browser.new_page()

    # Open website
    page.goto("https://safora.se/en/")

    page.mouse.wheel(0, 1000)

    # Click Contact Us
    page.click("text=Contact Us")

    # Wait for page load
    page.wait_for_timeout(3000)

    # Fill form fields
    page.fill('input[name="name"]', "Test User")
    page.fill('input[name="email"]', "testuser@gmail.com")
    page.fill('textarea', "This is a QA automation test.")

    # Submit form
    page.click('button[type="submit"]')

    # Wait to observe result
    page.wait_for_timeout(4000)

    print("Test completed successfully")

    # Close browser
    browser.close()