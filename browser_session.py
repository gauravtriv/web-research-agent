from playwright.sync_api import sync_playwright

class BrowserSession:

    def __init__(self):
        ##Storing browser session objects

        self.playwright = None
        self.browser=None
        self.page=None

    def start(self):

        ##Start playwright browser Engine

        self.playwright = sync_playwright().start()
        
        ## Launch visible Chromium browser

        self.browser = self.playwright.chromium.launch(
            headless=False,
            slow_mo=300
        )

        self.page = self.browser.new_page()

    def open(self,url:str):

        ## navigate to webpage

        self.page.goto(
            url,
            wait_until="domcontentloaded"
        )

        return self.page.url
    
    def fill(self, selector:str,text:str):

        ## Find requested page element

        element = self.page.locator(selector)

        ## Fill element with text

        element.fill(text)

    def click(self,selector:str):

        ## Locate and click element

        self.page.locator(selector).click()

    def read_page(self)->str:

        ## Extract visible webpage text

        return self.page.locator(
            "body"
        ).inner_text()
    
    def get_url(self)->str:

        ## Return content browser url

        return self.page.url
    
    def close(self):

        ## closing the webpage

        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()

        

    def get_page_state(self)->dict:
         
         ##Capture current browser information

         return {
        "url": self.page.url,
        "title": self.page.title(),
        "text": self.page.locator("body").inner_text()[:6000]
        
    }




   

    def press(self,selector:str,key:str):

        ## send key to element

        self.page.locator(selector).press(key)

    

    

        