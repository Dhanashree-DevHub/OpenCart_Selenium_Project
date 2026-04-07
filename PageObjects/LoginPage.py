from selenium.webdriver.common.by import By


class LoginPage:
    textbox_username_id = "input-username"
    textbox_password_id = "input-password"
    button_login_xpath = "//button[type='submit']"

    error_message_xpath = "//div[contains(@class, 'alert-danger')]"

    def __init__(self, driver):
        self.driver = driver

    def setUsername(self, username):
        self.driver.find_element(By.ID, self.textbox_username_id).clear()
        self.driver.find_element(By.ID, self.textbox_username_id).send_keys(username)

    def setPassword(self, password):
        self.driver.find_element(By.ID, self.textbox_password_id).clear()
        self.driver.find_element(By.ID, self.textbox_password_id).send_keys(password)

    def clickLogin(self):
        self.driver.find_element(By.XPATH, self.button_login_xpath).click()

    def getErrorMessage(self):
        return self.driver.find_element(By.XPATH, self.error_message_xpath).text

# """
# PageObjects/LoginPage.py
# OpenCart Admin Login Page — https://demo.opencart.com/admin
# """
# from selenium.webdriver.common.by import By
# from utilities.base_page import BasePage
# from utilities.logger import get_logger
#
# logger = get_logger(__name__)
#
#
# class LoginPageLocators:
#     USERNAME   = (By.ID, "input-username")
#     PASSWORD   = (By.ID, "input-password")
#     LOGIN_BTN  = (By.CSS_SELECTOR, "button[type='submit']")
#     PAGE_LOGO  = (By.CSS_SELECTOR, "h1.text-center")
#     ERROR_MSG  = (By.CSS_SELECTOR, ".alert-danger")
#     FORGOT_PWD = (By.LINK_TEXT, "Forgotten Password")
#
#
# class LoginPage(BasePage):
#     """Page Object for the OpenCart Admin login page."""
#
#     URL = "https://demo.opencart.com/admin"
#
#     def open(self) -> "LoginPage":
#         self.navigate_to(self.URL)
#         logger.info("Opened OpenCart Admin Login")
#         return self
#
#     def enter_username(self, username: str) -> "LoginPage":
#         self.type_text(*LoginPageLocators.USERNAME, text=username)
#         return self
#
#     def enter_password(self, password: str) -> "LoginPage":
#         self.type_text(*LoginPageLocators.PASSWORD, text=password)
#         return self
#
#     def click_login(self):
#         self.click(*LoginPageLocators.LOGIN_BTN)
#         logger.info("Login button clicked")
#
#     def login(self, username: str, password: str):
#         """Full login flow — chain username → password → submit."""
#         self.enter_username(username).enter_password(password).click_login()
#         logger.info(f"Login attempted: '{username}'")
#
#     def get_error(self) -> str:
#         return self.get_text(*LoginPageLocators.ERROR_MSG)
#
#     def is_error_shown(self) -> bool:
#         return self.is_visible(*LoginPageLocators.ERROR_MSG)
#
#     def is_login_page_loaded(self) -> bool:
#         return (self.is_visible(*LoginPageLocators.USERNAME) and
#                 self.is_visible(*LoginPageLocators.LOGIN_BTN))
#
#     def take_screenshot_login(self) -> str:
#         return self.take_screenshot("login_page")
#
#     # Assertions
#     def assert_login_page_loaded(self):
#         self.assert_visible(*LoginPageLocators.USERNAME, msg="Login page not loaded")
#
#     def assert_error_contains(self, text: str):
#         self.assert_text_contains(*LoginPageLocators.ERROR_MSG, expected=text)
