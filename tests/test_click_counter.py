import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


def file_url(path):
    return 'file:///' + os.path.abspath(path).replace('\\', '/')


def test_click_counter_10_times():
    html_path = os.path.join(os.path.dirname(__file__), '..', 'index.html')
    url = file_url(html_path)

    # Setup Chrome WebDriver
    options = webdriver.ChromeOptions()
    options.add_argument('--headless=new')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    try:
        driver.get(url)

        increment = driver.find_element(By.ID, 'increment')

        for expected in range(10):
            increment.click()
            # small wait for DOM update
            time.sleep(0.05)

            paragraphs = driver.find_elements(By.CSS_SELECTOR, '#output p')
            assert len(paragraphs) == expected + 1
            # textContent is available via .text
            texts = [p.text for p in paragraphs]
            assert texts[-1] == str(expected)

    finally:
        driver.quit()
