import data
from pages.contact_us_page import ContactUsPage
from pages.home_page import HomePage
from pathlib import Path

def test_contact_us_form(driver):

    # 1: Launch Browser
    # 2. Navigate to url
    driver.get(data.BASE_URL)

    # Initialize home page object
    home_page = HomePage(driver)

    # 3. Verify that home page is visible successfully
    assert home_page.is_page_visible()

    # 4. Click on 'Contact Us' button
    home_page.click_contact_us()

    contact_us_page = ContactUsPage(driver)

    # 5. Verify 'GET IN TOUCH' is visible
    assert contact_us_page.is_get_in_touch_visible()

    # 6. Enter name, email, subject and message
    contact_us_page.fill_contact_us_form(data.CONTACT_US_FORM)

    # 7. Upload file
    file_path = Path(__file__).resolve().parent.parent / "test_data" / "test_upload_img.jpg"
    contact_us_page.upload_file(file_path)

    # 8. Click 'Submit' button
    contact_us_page.click_submit_button()

    # 9. Click OK button
    contact_us_page.accept_alert()

    # 10. Verify success message 'Success! Your details have been submitted successfully.' is visible
    assert contact_us_page.verify_success_alert()

    # 11. Click 'Home' button and verify that landed to home page successfully
    contact_us_page.click_home_button()
    assert home_page.is_page_visible()

