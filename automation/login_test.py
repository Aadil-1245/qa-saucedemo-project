from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
import os

service = Service(r"C:\Users\aadil\OneDrive\Desktop\Chrome Driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.maximize_window()
driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

time.sleep(3)

os.makedirs("../screenshots", exist_ok=True)
driver.save_screenshot("../screenshots/selenium-login.png")

time.sleep(5)
driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
import os

service = Service(r"C:\Users\aadil\OneDrive\Desktop\Chrome Driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.maximize_window()
driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

time.sleep(3)

os.makedirs("../screenshots", exist_ok=True)
driver.save_screenshot("../screenshots/selenium-login.png")

time.sleep(5)
driver.quit()
