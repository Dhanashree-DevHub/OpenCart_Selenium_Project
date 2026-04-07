from selenium.webdriver.common.by import By


class ProductPage:
    menu_catalog_xpath = "//a[contains(text(), 'catalog']"
    menu_products_xpath = "//a[contains(text(),'Products']"

    def __init__(self, driver):
        self.driver = driver

    def clickCatalog(self):
        self.driver.find_element(By.XPATH, self.menu_catalog_xpath).click()

    def clickProducts(self):
        self.driver.find_element(By.XPATH, self.menu_products_xpath).click()