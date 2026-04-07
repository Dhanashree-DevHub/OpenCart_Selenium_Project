import pytest
from PageObjects.LoginPage import LoginPage
from PageObjects.DashboardPage import DashboardPage
from PageObjects.ProductPage import ProductPage
from utilities.customLogger import LogGen
from utilities.readProperties import ReadConfig


class Test_001_Product:

    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()
    logger = LogGen()

    def test_navigate_to_products(self, setup):
        self.logger.info("test navigation to ProductPage started ")

        self.driver = setup
        self.driver.get(self.baseURL)

        self.lp = LoginPage(self.driver)
        self.dp = DashboardPage(self.driver)
        self.pp = ProductPage(self.driver)

        ##Step 1: Login
        self.lp.setUsername(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()

        ###Step 2: validate Dashboard
        if self.dp.isDashboardDisplayed():
            self.logger.info("login successful")
        else:
            self.driver.save_screenshot("screenshots/login_fail.png")

        ##step 3: navigate to product

        self.pp.clickCatalog()
        self.pp.clickProducts()
        # Optional Validation (better than title check)
        if "product" in self.driver.page_source.lower():
            assert True
            self.logger.info("Navigation to Products Passed")
        else:
            self.driver.save_screenshot("screenshots/product_nav_fail.png")
            assert False
