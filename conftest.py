import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import data


#@pytest.fixture(scope="function")
#def driver():
    #"""Фикстура для инициализации и завершения работы WebDriver."""
    #chrome_options = Options()
    # Если хочешь запуск без окна браузера, можно поменять на True
    #headless = True

    #if headless:
        #chrome_options.add_argument("--headless=new")
        #chrome_options.add_argument("--disable-gpu")

    #chrome_options.add_argument("--no-sandbox")
    #chrome_options.add_argument("--disable-dev-shm-usage")
    #chrome_options.add_argument("--start-maximized")
    #chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    # Устанавливаем ChromeDriver через webdriver-manager
    #service = Service(ChromeDriverManager().install())
    #driver = webdriver.Chrome(service=service, options=chrome_options)
    #driver.implicitly_wait(5)
    #driver.get(data.Data.url)

    # Возвращаем драйвер в тест
    #yield driver

    # После завершения теста
    #driver.quit()

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import data

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    # В Docker обязательно headless
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")  # отключаем sandbox
    chrome_options.add_argument("--disable-dev-shm-usage")  # для /dev/shm
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(5)
    driver.get(data.Data.url)
    yield driver
    driver.quit()

