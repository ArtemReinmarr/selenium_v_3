import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By 
from .pages.custom_pages import CustomPages
from .pages.locators import CustomPageslocators
from.pages.links import WikiLinks

@pytest.mark.skip
def test_form_fill_in(browser):
    page = CustomPages(browser, WikiLinks.form_link)
    page.open()
    page.fill_in_form()

@pytest.mark.skip
def test_codes_links(browser):
    page = CustomPages(browser, WikiLinks.status_codes_link)
    page.open()
    page.go_to_codes_links()

@pytest.mark.skip
def test_uploading_file(browser):
    page = CustomPages(browser, WikiLinks.upload_page_link)
    page.open()
    page.upload_file()

@pytest.mark.skip
def test_downloading_file(browser):
    page = CustomPages(browser, WikiLinks.download_page_link)
    page.open()
    page.download_file()

@pytest.mark.skip
def test_downloading_files(browser):
    page = CustomPages(browser, WikiLinks.download_files_link)
    page.open()
    page.download_files()

@pytest.mark.skip
def test_clear_expectations(browser):
    page = CustomPages(browser, WikiLinks.blogspot_link)
    page.open()
    page.clear_expectations()

@pytest.mark.skip
def test_alert_accept(browser):
    page = CustomPages(browser, WikiLinks.alerts_link)
    page.open()
    page.accept_alert_after_click_button()

@pytest.mark.skip
def test_save_cookies(browser):
    page = CustomPages(browser, WikiLinks.cookie_link)
    page.open()
    page.login_and_save_cookies()

@pytest.mark.skip
def test_saved_cookies(browser):
    page = CustomPages(browser, WikiLinks.cookie_link)
    page.open()
    page.login_with_cookies()

@pytest.mark.skip
def test_add_cookie(browser):
    page = CustomPages(browser, WikiLinks.cookie_link)
    page.open()
    page.add_cookie()

@pytest.mark.skip
def test_delete_cookie(browser):
    page = CustomPages(browser, WikiLinks.cookie_link)
    page.open()
    page.delete_cookie()

@pytest.mark.skip
def test_basket_cookies(browser):
    page = CustomPages(browser, WikiLinks.book_link)
    page.open()
    page.basket_cookies()

@pytest.mark.skip
def test_checkboxes(browser):
    page = CustomPages(browser, WikiLinks.checkbox_link)
    page.open()
    page.checkboxes()

@pytest.mark.skip
def test_select(browser):
    page = CustomPages(browser, WikiLinks.dropdown_link)
    page.open()
    page.select()

@pytest.mark.skip
def test_key_press(browser):
    page = CustomPages(browser, WikiLinks.key_press_link)
    page.open()
    page.keyboard()

@pytest.mark.skip
def test_new_dropdown(browser):
    page = CustomPages(browser, WikiLinks.new_dropdown_link)
    page.open()
    page.new_select()

def test_multiselect(browser):
    page = CustomPages(browser, WikiLinks.new_dropdown_link)
    page.open()
    page.multiselect()