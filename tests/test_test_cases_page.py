import data
from pages.home_page import HomePage
from pages.test_cases_page import TestCasesPage


def test_test_cases_page(driver):

    # 1: Launch Browser
    # 2. Navigate to url
    driver.get(data.BASE_URL)

    # Initialize home page object
    home_page = HomePage(driver)

    # 3. Verify that home page is visible successfully
    assert home_page.is_page_visible()

    # 4. Click on 'Test Cases' button
    home_page.click_test_cases()

    test_cases_page = TestCasesPage(driver)

    # 5. Verify user is navigated to test cases page successfully
    assert test_cases_page.verify_test_cases_page()
