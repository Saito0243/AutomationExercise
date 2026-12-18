from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestCasesPage:

    #define locators as class attributes
    TEST_CASES_HEADING_LOCATOR = (By.CSS_SELECTOR, 'h2.title > b')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def verify_test_cases_page(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.TEST_CASES_HEADING_LOCATOR)
        )
