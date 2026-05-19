from selenium.webdriver.common.by import By


class BrowserKeyword:

    def __init__(self, driver):
        self.driver = driver

    def open_url(self, value):
        self.driver.get(value)

    def click(self, locator):
        by, value = locator.split("=")

        mapping = {
            "id":By.ID,
            "css":By.CSS_SELECTOR,
            "name":By.NAME,
            "xpath":By.XPATH
        }

        self.driver.find_element(mapping[by], value).click()

    def enter_text(self, locator, text):
        by, value = locator.split("=")

        mapping = {
            "id": By.ID,
            "css": By.CSS_SELECTOR,
            "name": By.NAME,
            "xpath": By.XPATH
        }

        self.driver.find_element(mapping[by], value).send_keys(text)

    def is_displayed(self, locator):
        by, value = locator.split("=")

        mapping = {
            "id": By.ID,
            "css": By.CSS_SELECTOR,
            "name": By.NAME,
            "xpath": By.XPATH
        }

        return self.driver.find_element(mapping[by], value).is_dispalyed()

