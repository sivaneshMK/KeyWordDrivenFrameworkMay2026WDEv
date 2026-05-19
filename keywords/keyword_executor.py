from keywords.browser_keywords import BrowserKeyword


class KeywordExecutor:

    def __init__(self, driver):
        self.browser = BrowserKeyword(driver)

    def execute(self, keyword, locator=None, value=None):
        action= {
            "OPEN": lambda :self.browser.open_url(value),
            "CLICK": lambda :self.browser.click(locator),
            "INPUT": lambda: self.browser.enter_text(locator, value),
            "IS_DISPLAYED": lambda :self.browser.is_displayed(locator=locator)
        }
        action = action.get(keyword.upper())

        if not action:
            raise  Exception(f"Keyword not found:{keyword}")

        action()
