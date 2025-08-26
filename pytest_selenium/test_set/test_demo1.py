# Any file in pytest should start with test_
# Test method name in pytest standard should start with test_ or end with _test
## option -k stand for method names containing the String e,g py.test.exe -k CreditCard -v -s
## -v is for verbos
# logs out put on console
### to execute single file py.test.exe test_demo1.py -v -s
## -m to run tests which are marked using @pytest.mark.smoke , smoke is a group name or tag name
## @pytest.mark.skip to skip the test
# @pytest.mark.xfail to run but don't report status
## fixtures used to run before test setup and after test tear down method
## fixtures method is placed in the conftest.py file and the method is avilable to all the tests in that folder
## if you have multiple tests wants to use fixtures, define each test in different method and make all methods part of a class
### in the class before you define the class use @pytest.mark.usefixtures("setup")
### The name of the class should start with "Test"
### we can use fixtures to send data to the tests by using a method as pytest.fixture and returning the required data from the fixture method
### pytest-xdist plugin needs to be installed to run tests in parallel using pytest, we need to use option -n <numer of thresd> or -n auto
### @pytest.mark.parametrize("test_list_item", test_list) @pytest.mark.parametrize annotation needs to be used to get mutiple data sets from the json object "test_list"
"""
following is the json object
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




"""




import pytest


@pytest.mark.smoke
def test_firstProgram():
    print("Hello world")

@pytest.mark.xfail
def test_CreditCard():
    print("Wel Come")


