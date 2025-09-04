from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
import time

options = uc.ChromeOptions()
options.headless = False
driver = uc.Chrome(options=options)
driver.get("https://twitter.com/home")
time.sleep(60)
element = driver.find_element(By.XPATH, "/html/body/div[2]/main/div/div[2]/section/div/div/div/div[1]/article/div[2]/img")
print(element)
driver.refresh()



