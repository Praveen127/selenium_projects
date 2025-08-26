import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# service_obj=Service("D:\\chromeDriver\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe")
# driver = webdriver.Chrome(service=service_obj)
service_obj = Service("D:\\chromeDriver\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.implicitly_wait(2)
# driver.find_element(By.CSS_SELECTOR,"input[type='search']").send_keys("ber")
driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
time.sleep(2)
my_product_names = ["Cucumber - 1 Kg","Raspberry - 1/4 Kg","Strawberry - 1/4 Kg"]
Names = []
productName = driver.find_elements(By.CSS_SELECTOR,"h4[class='product-name']")
for product in productName:
    print(product.text)
    Names.append(product.text)
assert my_product_names == Names



results = driver.find_elements(By.XPATH, "//div[@class='products']/div")
count = len(results)
print(count)
assert count > 0

for result in results:
    result.find_element(By.XPATH, "div/button").click()


driver.find_element(By.XPATH, "//img[@alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.CLASS_NAME, "promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CLASS_NAME, "promoBtn").click()
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.CLASS_NAME, "promoInfo")))
apply_text = driver.find_element(By.CLASS_NAME, "promoInfo").text
print(apply_text)
assert "Code applied " in apply_text
prices = driver.find_elements(By.CSS_SELECTOR,"tr td:nth-child(5) p")
sum = 0
for price in prices:
    sum = sum + int(price.text)

print("total Sum :", sum)

total_Amount = int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)

assert sum == total_Amount

discount = int(driver.find_element(By.CSS_SELECTOR,".discountPerc").text.split("%")[0])
discount_Amount = 0
if discount > 0:
    discount_amount = (discount*total_Amount)/100

afterDiscount_Amount = total_Amount - discount_amount
print("total_Amount=", total_Amount, "\ndiscount_amount=", discount_amount, "\nafterDiscount_Amount=", afterDiscount_Amount)
assert afterDiscount_Amount <= total_Amount







print("Done")



time.sleep(10)