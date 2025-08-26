import time

from selenium import webdriver
from selenium.webdriver.chrome import service
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

service_obj=Service("D:\\chromeDriver\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
checkBoxes = driver.find_elements(By.XPATH,"//input[@type='checkbox']")
for checkbox in checkBoxes:
    if checkbox.get_attribute("value") == "option2":
        checkbox.click()
        assert checkbox.is_selected()
        break

# radioButtons = driver.find_elements(By.XPATH,"//input[@type='radio']")
# for radioButton in radioButtons:
#     if radioButton.get_attribute("value") == "radio2":
#         radioButton.click()
#         assert radioButton.is_selected()
#         break

### Since position of radio buttons wouldn't change so no need to use for loop to select the required radio button
radioButtons = driver.find_elements(By.XPATH,"//input[@type='radio']")
radioButtons[2].click()
assert radioButtons[2].is_selected()

assert driver.find_element(By.ID,"displayed-text").is_displayed()
driver.find_element(By.ID,"hide-textbox").click()
assert not driver.find_element(By.ID,"displayed-text").is_displayed()






time.sleep(10)