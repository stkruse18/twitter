import json
import requests
import cv2
import numpy as np
import pytesseract
f = open('SearchTimeline.json')
text = json.load(f)
url = (text['data']['search_by_raw_query']['search_timeline']['timeline']['instructions'][0]['entries'][0]['content']['itemContent']['tweet_results']['result']['legacy']['entities']['media'][0]['media_url_https'])

#url = 'https://pbs.twimg.com/media/GB1PcE3aAAAHCr6.jpg'

# Fetch the image from the URL
response = requests.get(url)
image_array = np.asarray(bytearray(response.content), dtype=np.uint8)

# Decode the image
image_path = cv2.imdecode(image_array, cv2.IMREAD_GRAYSCALE)
thresh = cv2.threshold(image_path, 150, 255, cv2.THRESH_BINARY_INV)[1]



data = pytesseract.image_to_string(thresh, lang='eng',config='--psm 6')
print(data)