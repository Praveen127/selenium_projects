from selenium.webdriver.common.by import By

from pytest_selenium.pageObjects.shopPage import ShopPage
from pytest_selenium.utils.BrowserUtils import BrowserUtils


#### examples of using regular expression
### regular expression in XPATH //a[contains(@href,'shop')]
#### XPATH without using regular expression = //a[@href='/angularpractice/shop']
#### regular expression in CSS Selector a[href*='shop']
### CSS SELECTOR without using CSS =  a[href='/angularpractice/shop']
# time.sleep(120)
# alert = driver.switch_to.alert.accept()

class LoginPage(BrowserUtils):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.NAME, "password")
        self.sign_button = (By.ID, "signInBtn")

    def login(self, user_name, pass_word):
        self.driver.find_element(*self.username_input).send_keys(user_name)
        self.driver.find_element(*self.password_input).send_keys(pass_word)
        self.driver.find_element(*self.sign_button).click()
        shop_page = ShopPage(self.driver)
        return shop_page
