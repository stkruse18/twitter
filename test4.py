import requests
from bs4 import BeautifulSoup
from lxml import etree
html = requests.get("http://books.toscrape.com/")
soup = BeautifulSoup(html.text, "html.parser")
dom =  etree.HTML(str(soup))
images = soup.findAll('img')
for image in images:
    # Print image source
    print(image['src'])
    # Print alternate text
    print(image['alt'])