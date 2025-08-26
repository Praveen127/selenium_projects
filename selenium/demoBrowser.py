import time

from selenium import webdriver
from selenium.webdriver.chrome import service
from selenium.webdriver.chrome.service import Service

service_obj=Service("D:\\chromeDriver\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
#driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com")
driver.maximize_window()
print(driver.title)
print(driver.current_url)
driver.close()


driver_2 = webdriver.Firefox()
driver_2.get("https://rahulshettyacademy.com")
driver_2.maximize_window()
print(driver_2.title)
print(driver_2.current_url)
time.sleep(5)
driver_2.close()
