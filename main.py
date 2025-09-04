import requests
from PIL import Image,ImageOps
from io import BytesIO
import pytesseract
import re
import cv2
import pyperclip
import time
import json
import numpy as np
import json
import undetected_chromedriver as uc
import time
import requests
from bs4 import BeautifulSoup
import pyautogui




def extract_text_from_image(url):
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))
    text = pytesseract.image_to_string(img)
    return text

#print(extract_text_from_image('https://pbs.twimg.com/media/GB1PcE3aAAAHCr6?format=jpg&name=medium'))

image_path = r"/Users/stephenkruse/Downloads/GB1PcE3aAAAHCr6.jpg"
#image_path = r"/Users/stephenkruse/Downloads/F5i20iJWgAA5Cip.jpg"
#Works

# Opening the image & storing it in an image object
"""img = Image.open(image_path)
img = ImageOps.invert(img)

# Providing the tesseract executable
# location to pytesseract library

# Passing the image object to image_to_string() function
# This function will extract the text from the image
text = pytesseract.image_to_string(img)
#Kind of works with psm6 and inverted
text = pytesseract.image_to_string(img, config="--psm 6")

# Displaying the extracted text
print(text[:-1])"""

def find_code(text):
    #works
    match = re.search(r'\b[\w-]*-\w+-[\w-]*\b', text)
    if match:
        return match.group(0)
    return None


#print(find_code(text))
def computerimagetotext():
    image = cv2.imread(image_path, 0)
    thresh = cv2.threshold(image, 150, 255, cv2.THRESH_BINARY_INV)[1]

    data = pytesseract.image_to_string(thresh, lang='eng', config='--psm 6')
    # print(data)
    print(find_code(data))


def urltotext(url):
    #url = 'https://pbs.twimg.com/media/GB1PcE3aAAAHCr6.jpg'
    #url = 'https://pbs.twimg.com/media/F5i20iJWgAA5Cip.jpg'

    # Fetch the image from the URL
    response = requests.get(url)
    image_array = np.asarray(bytearray(response.content), dtype=np.uint8)

    # Decode the image
    image_path = cv2.imdecode(image_array, cv2.IMREAD_GRAYSCALE)
    thresh = cv2.threshold(image_path, 150, 255, cv2.THRESH_BINARY_INV)[1]

    data = pytesseract.image_to_string(thresh, lang='eng', config='--psm 6')
    return find_code(data)


def pleasegod():
    cookies = {
        'kdt': 'gim6umaieJLL4mubfDGduyx2ePdo7NlXpNjefCf8',
        'auth_token': '52020a95959f510de8688e6af36db3c7b36c5f6a',
        'twid': 'u%3D2910376166',
        'ads_prefs': '"HBERAAA="',
        'guest_id': 'v1%3A171793989833625768',
        'ct0': '5e29b0852adb06dce29887fb21de056e5fb15c6a73bffc518c7735be134c7bc00502b31be3291c337fb6e1663a523a1e5d9422d68f23e0059c8620fc9f68a27bdf8997ff72dd156ede2d2319672a063f',
        'guest_id_marketing': 'v1%3A171793989833625768',
        'guest_id_ads': 'v1%3A171793989833625768',
        'personalization_id': '"v1_rE+pkaJet/zBQXeg1I7wrA=="',
        'lang': 'en',
    }

    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:128.0) Gecko/20100101 Firefox/128.0',
        'Accept': '*/*',
        'Accept-Language': 'en-US,en;q=0.5',
        # 'Accept-Encoding': 'gzip, deflate, br, zstd',
        'Referer': 'https://twitter.com/search?q=Void%20where%20prohibited.%20VC&src=recent_search_click&f=live',
        'content-type': 'application/json',
        'X-Client-UUID': '6b608cdd-0753-4cd9-ba76-cc8490ade404',
        'x-twitter-auth-type': 'OAuth2Session',
        'x-csrf-token': '5e29b0852adb06dce29887fb21de056e5fb15c6a73bffc518c7735be134c7bc00502b31be3291c337fb6e1663a523a1e5d9422d68f23e0059c8620fc9f68a27bdf8997ff72dd156ede2d2319672a063f',
        'x-twitter-client-language': 'en',
        'x-twitter-active-user': 'yes',
        'x-client-transaction-id': 'o+6klTWi/UstPyx7IcPOLNulMDBctJcSsQnNtswOdOqJoc4N3JRA3hZXVozk+E7TodgB5KEIrUiKNt4MkiyrICGv45mKoA',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-origin',
        'authorization': 'Bearer AAAAAAAAAAAAAAAAAAAAANRILgAAAAAAnNwIzUejRCOuH5E6I8xnZz4puTs%3D1Zv7ttfk8LF81IUq16cHjhLTvJu4FA33AGWWjCpTnA',
        'Connection': 'keep-alive',
        # 'Cookie': 'kdt=gim6umaieJLL4mubfDGduyx2ePdo7NlXpNjefCf8; auth_token=52020a95959f510de8688e6af36db3c7b36c5f6a; twid=u%3D2910376166; ads_prefs="HBERAAA="; guest_id=v1%3A171793989833625768; ct0=5e29b0852adb06dce29887fb21de056e5fb15c6a73bffc518c7735be134c7bc00502b31be3291c337fb6e1663a523a1e5d9422d68f23e0059c8620fc9f68a27bdf8997ff72dd156ede2d2319672a063f; guest_id_marketing=v1%3A171793989833625768; guest_id_ads=v1%3A171793989833625768; personalization_id="v1_rE+pkaJet/zBQXeg1I7wrA=="; lang=en',
        # Requests doesn't support trailers
        # 'TE': 'trailers',
    }

    params = {
        'variables': '{"rawQuery":"Void where prohibited. VC","count":20,"querySource":"recent_search_click","product":"Latest"}',
        'features': '{"rweb_tipjar_consumption_enabled":true,"responsive_web_graphql_exclude_directive_enabled":true,"verified_phone_label_enabled":false,"creator_subscriptions_tweet_preview_api_enabled":true,"responsive_web_graphql_timeline_navigation_enabled":true,"responsive_web_graphql_skip_user_profile_image_extensions_enabled":false,"communities_web_enable_tweet_community_results_fetch":true,"c9s_tweet_anatomy_moderator_badge_enabled":true,"articles_preview_enabled":true,"tweetypie_unmention_optimization_enabled":true,"responsive_web_edit_tweet_api_enabled":true,"graphql_is_translatable_rweb_tweet_is_translatable_enabled":true,"view_counts_everywhere_api_enabled":true,"longform_notetweets_consumption_enabled":true,"responsive_web_twitter_article_tweet_consumption_enabled":true,"tweet_awards_web_tipping_enabled":false,"creator_subscriptions_quote_tweet_preview_enabled":false,"freedom_of_speech_not_reach_fetch_enabled":true,"standardized_nudges_misinfo":true,"tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled":true,"rweb_video_timestamps_enabled":true,"longform_notetweets_rich_text_read_enabled":true,"longform_notetweets_inline_media_enabled":true,"responsive_web_enhance_cards_enabled":false}',
    }

    response = requests.get(
        'https://twitter.com/i/api/graphql/6uoFezW1o4e-n-VI5vfksA/SearchTimeline',
        params=params,
        cookies=cookies,
        headers=headers,
    )
    ok = response.json()
    url = (ok['data']['search_by_raw_query']['search_timeline']['timeline']['instructions'][0]['entries'][0]['content']['itemContent']['tweet_results']['result']['legacy']['entities']['media'][0]['media_url_https'])
    urltotext(url)


def pleasegod2():

    options = uc.ChromeOptions()
    options.headless = False
    driver = uc.Chrome(options=options)
    driver.get("https://twitter.com/home")
    time.sleep(45)
    for i in range(0,999999):
        time.sleep(2)
        html = driver.page_source
        soup = BeautifulSoup(html)
        images = soup.findAll('img')
        fierce = 'https://pbs.twimg.com/media/GW049HAWYAAbt9L?format=jpg&name=medium'
        def contains_media(url):
            return "media" in url

        for image in images:
            print(i)
            print(image)
            # Print image source
            if contains_media(image['src']) == True:
                fierce = image['src']
                print(fierce)
                break

        code = urltotext(fierce)
        if code is None:
            code = 'cow'
        pyautogui.moveTo(1352, 321)
        pyautogui.doubleClick()
        pyautogui.typewrite(code)
        pyautogui.moveTo(1368, 432)
        pyautogui.click()
        time.sleep(2)
        pyautogui.moveTo(1364, 691)
        pyautogui.click()
        time.sleep(15)
        driver.refresh()


    #YASSSS

pleasegod2()