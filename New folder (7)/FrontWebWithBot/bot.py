import sys
import os
import base64
import logging
import urllib.parse
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(level=logging.INFO)

HOST = os.environ.get("HOST")
target = sys.argv[1]


path_bytes = base64.b64decode(target.encode("ascii"))
path = path_bytes.decode("ascii")
logging.info(f"Decoded path: {path}")


chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--headless')
chrome_options.add_argument('--disable-dev-shm-usage')
chrome_options.add_argument("--ignore-certificate-errors")
chrome_options.add_argument("--disable-features=Upgrade-Insecure-Requests")
chrome_options.add_argument("--disable-features=BlockInsecurePrivateNetworkRequests")

driver = webdriver.Chrome('/usr/lib/chromium/chromedriver', options=chrome_options)
driver.implicitly_wait(3)

try:
    safe_path = urllib.parse.quote(path, safe="/:?&=")
    url = f"http://{HOST}{safe_path}"
    logging.info(f"Opening URL: {url}")
    driver.get(url)

    try:
        
        submit_btn = WebDriverWait(driver, 3).until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='submit']"))
        )
        logging.info("Clicked on <input type='submit'> button")
        submit_btn.click()

    except:
        logging.info("No <input type='submit'> found, trying element with id='submit'")
        try:
            submit_btn = WebDriverWait(driver, 3).until(
                EC.presence_of_element_located((By.ID, "submit"))
            )
            submit_btn.click()
            logging.info("Clicked on element with id='submit'")
        except:
            logging.warning("No submit element found at all")

    
    sleep(5)
    logging.info("Waited 5 seconds after click")

except Exception as e:
    logging.exception("Error occurred")

finally:
    driver.quit()
