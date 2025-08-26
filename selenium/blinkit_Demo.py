import time

from selenium import webdriver
from selenium.webdriver.chrome import service
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

service_obj=Service("D:\\chromeDriver\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.implicitly_wait(10)
name = "Praveen"

driver.get("https://blinkit.com/")
time.sleep(2)
driver.find_element(By.CLASS_NAME,"DownloadAppModal__ContinueLink-sc-1wef47t-12").click()
driver.find_element(By.CLASS_NAME,"GetLocationModal__UseLocation-sc-jc7b49-6").click()
time.sleep(2)
driver.find_element(By.XPATH,"//div[text()='Vegetables & Fruits']").click()

time.sleep(30)