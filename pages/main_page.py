import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from .base_page import BasePage
from .locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ex
import time

link = "https://www.wikipedia.org/" 

class MainPage(BasePage):
    def go_to_wiki_main_page(self):
        self.open()
        title = self.browser.title
        print(f"\n{title}")
        self.browser.find_element(*MainPageLocators.RU_LINK).click()
        self.browser.back()
        assert self.browser.current_url == link, "Not Wikipedia site"

    def go_to_cumans_page(self, timeout=4):
        WebDriverWait(self.browser, timeout).until(ex.element_to_be_clickable(MainPageLocators.SEARCH_FIELD))
        initial_url = self.browser.current_url
        self.browser.find_element(*MainPageLocators.SEARCH_FIELD).send_keys("cumans")
        self.browser.find_element(*MainPageLocators.SEARCH_BUTTON).click()
        WebDriverWait(self.browser, timeout).until(ex.url_changes(initial_url))
        assert "Cumans" in self.browser.current_url, "No Cumans page"

    def drop_suggestion_field(self, timeout=4):
        WebDriverWait(self.browser, timeout).until(ex.element_to_be_clickable(MainPageLocators.SEARCH_FIELD))
        self.browser.find_element(*MainPageLocators.SEARCH_FIELD).send_keys("cumans")
        WebDriverWait(self.browser, timeout).until(ex.visibility_of_element_located(MainPageLocators.SUGGESTION_DROPDAWN))
        assert self.browser.find_element(*MainPageLocators.SUGGESTION_DROPDAWN).get_attribute("class") == "suggestions-dropdown", "No suggestion dropdawn field"

    def clear_search_field(self, timeout=4):
        WebDriverWait(self.browser, timeout).until(ex.element_to_be_clickable(MainPageLocators.SEARCH_FIELD))
        self.browser.find_element(*MainPageLocators.SEARCH_FIELD).send_keys("cumans")
        assert self.browser.find_element(*MainPageLocators.SEARCH_FIELD).get_attribute("value") == "cumans", "Field value is wrong"
        self.browser.find_element(*MainPageLocators.SEARCH_FIELD).clear()
        assert self.browser.find_element(*MainPageLocators.SEARCH_FIELD).get_attribute("value") == "", "Field not clear"

