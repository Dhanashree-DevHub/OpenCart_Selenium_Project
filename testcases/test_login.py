import pytest
import time
from PageObjects.LoginPage import LoginPage
from PageObjects.DashboardPage import DashboardPage
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen


class Test_Login:

    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()
    logger = LogGen()

    ##VAlid Login testcases
    def test_valid_login(self, setup):
        self.logger.info("valid Login Test Started")

        self.driver = setup
        self.driver.get(self.baseURL)
        print("Base URL is:", self.baseURL)
        time.sleep(4)

        self.lp = LoginPage(self.driver)  ##Object creation
        self.dp = DashboardPage(self.driver)

        self.lp.setUsername(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()

        if self.dp.isDashboardDisplayed():
            assert True
        else:
            self.driver.save_screenshot("screenshots/valid_login_fail.png")
            assert False



