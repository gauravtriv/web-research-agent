from playwright.sync_api import sync_playwright

def search_wikipedia(query:str)->str:

    with sync_playwright() as playwright:

        browser = playwright.chromium.launch(
            headless=True
        )

        page = browser.new_page()

        page.goto(
            "https://en.wikipedia.org",
            wait_until="domcontentloaded"
        )

        ##Locating wikipedia search input

        search_box= page.locator("#searchInput")

        ## Now enter requested search query

        search_box.fill(query)

        page.locator(
            "#searchform button"
        ).first.click()

        page.wait_for_url(
            "**/wiki/**",
            timeout=10000
        )

        ## Extract visible article text

        text = page.locator(
            "#mw-content-text"
        ).inner_text()

        browser.close()

        return text
    

def read_webpage(url:str)->str:

    #Start playwright browser engine

    with sync_playwright as playwright:

        # Launch fast headless chromium

        browser = playwright.chromium.launch(
            headless=True
        )

        # Create fresh browser page

        page = browser.new_page()

        try:

            # Navigate to requested webpage

            page.goto(
                url,
                wait_until="domcontentloaded",
                timeout = 15000
            )

            text = page.locator("body").inner_text()

            return text
        

        finally:

            # Close browser safely

            browser.close()

