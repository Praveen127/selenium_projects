import json
import time

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pytest_selenium.pageObjects.login import LoginPage
from pytest_selenium.pageObjects.shopPage import ShopPage

test_data_path = '../data/test_endToEndTest.json'
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]
    print(test_list)


@pytest.mark.parametrize("test_list_item", test_list)
class TestEndToEnd:
    def test_e2e(self, browser_instance,test_list_item):
        driver = browser_instance
        driver.maximize_window()
        login_page = LoginPage(driver)
        print(login_page.get_title())
        shop_page = login_page.login(test_list_item["userEmail"], test_list_item["userPassword"])
        print(shop_page.get_title())
        shop_page.add_product_to_cart(test_list_item["productName"])
        driver.maximize_window()
        # driver.implicitly_wait(10)
        checkout_confirmation = shop_page.go_to_cart()
        print(checkout_confirmation.get_title())
        checkout_confirmation.checkout()
        checkout_confirmation.enter_deliver_address("Ind")
        checkout_confirmation.validate_order()
        time.sleep(10)
        # driver.close()
