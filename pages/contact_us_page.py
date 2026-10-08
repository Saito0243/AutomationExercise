# Imports
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Define page class
class ContactUsPage:

    # Define Locators as class attributes
    GET_IN_TOUCH_LOCATOR = (By.XPATH, "//h2[contains(@class, 'title') and text()='Get In Touch']")
    NAME_FIELD_LOCATOR = (By.CSS_SELECTOR, 'input[data-qa="name"]')
    EMAIL_FIELD_LOCATOR = (By.CSS_SELECTOR, 'input[data-qa="email"]')
    SUBJECT_FIELD_LOCATOR = (By.CSS_SELECTOR, 'input[data-qa="subject"]')
    MESSAGE_FIELD_LOCATOR = (By.CSS_SELECTOR, 'textarea[data-qa="message"]')
    UPLOAD_FILE_LOCATOR = (By.NAME, "upload_file")
    SUBMIT_BUTTON_LOCATOR = (By.CSS_SELECTOR, 'input[data-qa="submit-button"]')
    SUCCESS_ALERT_LOCATOR = (By.CLASS_NAME, 'alert-success')
    HOME_BUTTON_LOCATOR = (By.CSS_SELECTOR, "a.btn.btn-success")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Method to check if "Get in Touch" message is visible
    def is_get_in_touch_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.GET_IN_TOUCH_LOCATOR)
        )

    # Method to enter data into Name field
    def enter_name(self, name):
        self.driver.find_element(*self.NAME_FIELD_LOCATOR).send_keys(name)

    # Method to enter data into Email field
    def enter_email(self, email):
        self.driver.find_element(*self.EMAIL_FIELD_LOCATOR).send_keys(email)

    # Method to enter data into Subject field
    def enter_subject(self, subject):
        self.driver.find_element(*self.SUBJECT_FIELD_LOCATOR).send_keys(subject)

    # Method to enter data into Message field
    def enter_message(self, message):
        self.driver.find_element(*self.MESSAGE_FIELD_LOCATOR).send_keys(message)

    # Consolidate methods for filling the Contact Us form
    def fill_contact_us_form(self, contact_form):
        self.enter_name(contact_form["name"])
        self.enter_email(contact_form["email"])
        self.enter_subject(contact_form["subject"])
        self.enter_message(contact_form["message"])

    # Method to set file to be uploaded
    def upload_file(self, file_path):
        self.driver.find_element(*self.UPLOAD_FILE_LOCATOR).send_keys(str(file_path))

    # Method to click form's Submit button
    def click_submit_button(self):
        self.driver.find_element(*self.SUBMIT_BUTTON_LOCATOR).click()

    # Method to accept alert message on submit
    def accept_alert(self):
        alert = self.wait.until(EC.alert_is_present())
        alert.accept()

    # Method to verify Success message is displayed after submit
    def verify_success_alert(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SUCCESS_ALERT_LOCATOR)
        )

    # Method to click the home button following a successful submit
    def click_home_button(self):
        self.driver.find_element(*self.HOME_BUTTON_LOCATOR).click()