from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
from .pages.main_page import MainPage
from .pages.base_page import BasePage
from .pages.links import WikiLinks
from .pages.locators import MainPageLocators
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ex

@pytest.fixture(scope="session")
def result():
    result = []
    return result

@pytest.mark.skip
def test_current_url(browser):
    browser.get(WikiLinks.link)
    browser.find_element(By.XPATH, '//*[@id="js-link-box-ru"]/strong').click()
    url = browser.current_url
    assert url == 'https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B3%D0%BB%D0%B0%D0%B2%D0%BD%D0%B0%D1%8F_%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D0%B0', "Wrong URL"

@pytest.mark.skip
def test_wiki_main_page_navigation(browser):
    page = MainPage(browser, WikiLinks.link)
    page.go_to_wiki_main_page()

@pytest.mark.skip
def test_result(result):
    print(f"Title is '{result[0]}'")

@pytest.mark.skip
def test_page_source(browser):
    browser.get(WikiLinks.link)
    page_source = browser.page_source
    with open("page_source.txt", "w", encoding='utf-8') as file:
        file.writelines(page_source)

link_blog = "https://hyperskill.org/courses"

@pytest.mark.skip
def test_link_blog(browser):
    browser.get(link_blog)
    WebDriverWait(browser, 3).until(ex.element_to_be_clickable(MainPageLocators.PYTHON_NAV_LINK))
    browser.find_element(*MainPageLocators.PYTHON_NAV_LINK).click()
    WebDriverWait(browser, 5).until(ex.url_to_be("https://hyperskill.org/courses?category=1"))
    assert browser.current_url == "https://hyperskill.org/courses?category=1"

@pytest.mark.skip
def test_suggestion_dropdawn_field(browser):
    page = MainPage(browser, WikiLinks.link)
    page.open()
    page.drop_suggestion_field()

@pytest.mark.skip
def test_go_to_cumans_page(browser):
    page = MainPage(browser, WikiLinks.link)
    page.open()
    page.go_to_cumans_page()

@pytest.mark.skip
def test_clear_search_field(browser):
    page = MainPage(browser, WikiLinks.link)
    page.open()
    page.clear_search_field()

@pytest.mark.skip
def test_automation(browser):
    browser.get("https://whatplantisthis.io/")
    time.sleep(5)

if __name__ == "__main__":
    pytest.main()
