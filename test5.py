from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
import time
import requests
from bs4 import BeautifulSoup
from lxml import etree
options = uc.ChromeOptions()
options.headless = False
driver = uc.Chrome(options=options)
driver.get("https://twitter.com/home")
time.sleep(45)
html = driver.page_source
soup = BeautifulSoup(html)
dom =  etree.HTML(str(soup))
images = soup.findAll('img')
def contains_media(url):
    return "media" in url
for image in images:
    # Print image source
    if contains_media(image['src']) == True:
        fierce = image['src']
        break
print(fierce)

