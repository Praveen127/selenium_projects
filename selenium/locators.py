import time

from selenium import webdriver
from selenium.webdriver.chrome import service
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

service_obj=Service("D:\\chromeDriver\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.find_element(By.CSS_SELECTOR,"input[name='name']").send_keys("Praveen")
driver.find_element(By.NAME,"email").send_keys("hello@gmail.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("123456")
##### static drop down
drop_down = Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
drop_down.select_by_index(1)
time.sleep(5)
drop_down.select_by_visible_text("Male")
time.sleep(5)
##########################################
driver.find_element(By.ID,"exampleCheck1").click()
## valid xpath selectors = //tagname[@attribute='value'] -> //input[@type='submit']
## valid CSS selectors = tagname[attribure='vale'] -> input[type=submit] , #id, .classname
driver.find_element(By.XPATH, "//input[@type='submit']").click()
driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("Hello Praveen")
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()
message = driver.find_element(By.CLASS_NAME,"alert-success").text
assert("Success" in message)
print(message)

time.sleep(10)
