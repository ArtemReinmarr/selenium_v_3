import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import os

preferences = {"download.default_directory": os.path.join(os.getcwd(), "downloads")}

@pytest.fixture(scope="function")
def browser():
    options = Options()
    options.page_load_strategy = 'normal'
    options.add_argument('--incognito')
    #options.add_argument('--disable-blink-features=AutomationControlled')
    #options.add_argument('--user-agent=Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Mobile Safari/537.36')
    options.add_experimental_option("prefs", preferences)
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(4)
    yield browser
    browser.quit()

'''
def pytest_addoption(parser):
    parser.addoption('--browser_name', action='store', default='chrome', help='choose browser: chrome or firefox')
    parser.addoption('--language', action='store', default="en", help='choose language')

@pytest.fixture(scope="function")
def browser(request):
    browser_name = request.config.getoption("browser_name")
    user_language = request.config.getoption("language")
    options = Options()
    options.add_argument('--incognito')
    options.add_experimental_option('prefs', {'intl.accept_languages': user_language})
    browser = None
    if browser_name == "chrome":
        browser = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        browser = webdriver.Firefox()
    else:
        raise pytest.UsageError('--browser_name must be chrome or firefox')
    browser.implicitly_wait(5)
    yield browser
    browser.quit()'''
