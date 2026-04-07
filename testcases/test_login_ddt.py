import pytest
from PageObjects.LoginPage import LoginPage
from PageObjects.DashboardPage import  DashboardPage
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
from utilities import XLUtils


class Test_Login_DDT:

    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen()
    path = "TestData/LoginData.xlsx"

    def test_login_ddt(self, setup):
        self.logger.info("********Login DDT Test started*******")

        self.driver = setup
        self.driver.get(self.baseURL)

        rows = XLUtils.getRowCount(self.path, 'Login')

        for r in range(2, rows + 1):
             username = XLUtils.readData(self.path, 'Login', r, 2)
             password = XLUtils.readData(self.path, 'Login', r, 3)
             expected = XLUtils.readData(self.path, 'Login', r, 4)

             self.lp = LoginPage(self.driver)
             self.dp = DashboardPage(self.driver)

             self.lp.setUsername(username)
             self.lp.setPassword(password)
             self.lp.clickLogin()

             if self.dp.isDashboardDisplayed():
                 actual = "Pass"
                 self.dp.clickLogout()
             else:
                 actual = "Fail"

             XLUtils.writeData(self.path, 'Login', r, 5, actual)

             assert actual == expected, f"Failed at row {r}"



