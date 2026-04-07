from selenium.webdriver.common.by import By

class DashboardPage:

    dashboard_heading_xpath = "//title[normalize-space()='Dashboard']"
    logout_xpath = "//a[@title= 'Logout]"

    def __init__(self, driver):
        self.driver = driver

    def isDashboardDisplayed(self):
        return len(self.driver.find_element(By.XPATH, self.dashboard_heading_xpath)) > 0

    def clickLogout(self):
        self.driver.find_element(By.XPATH, self.logout_xpath).click()