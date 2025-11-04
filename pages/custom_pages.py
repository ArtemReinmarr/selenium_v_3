import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ex
from .base_page import BasePage
from .locators import CustomPageslocators
import time
import os

class CustomPages(BasePage):
    def fill_in_form(self, timeout=3):
        WebDriverWait(self.browser, timeout).until(ex.element_to_be_clickable(CustomPageslocators.FULL_NAME_FIELD))
        self.browser.find_element(*CustomPageslocators.FULL_NAME_FIELD).clear()
        self.browser.find_element(*CustomPageslocators.FULL_NAME_FIELD).send_keys("Foma")
        assert self.browser.find_element(*CustomPageslocators.FULL_NAME_FIELD).get_attribute("value") == "Foma", "Invalid name"
        self.browser.find_element(*CustomPageslocators.EMAIL_FIELD).clear()
        self.browser.find_element(*CustomPageslocators.EMAIL_FIELD).send_keys("foma@gmail.com")
        assert self.browser.find_element(*CustomPageslocators.EMAIL_FIELD).get_attribute("value") == "foma@gmail.com", "Invalid email"
        self.browser.find_element(*CustomPageslocators.CURRENT_ADDRESS_FIELD).clear()
        self.browser.find_element(*CustomPageslocators.CURRENT_ADDRESS_FIELD).send_keys("15-th street")
        assert self.browser.find_element(*CustomPageslocators.CURRENT_ADDRESS_FIELD).get_attribute("value") == "15-th street", "Invalid current address"
        self.browser.find_element(*CustomPageslocators.PERMANENT_ADDRESS_FIELD).clear()
        self.browser.find_element(*CustomPageslocators.PERMANENT_ADDRESS_FIELD).send_keys("16-th street")
        assert self.browser.find_element(*CustomPageslocators.PERMANENT_ADDRESS_FIELD).get_attribute("value") == "16-th street", "Invalid permanent address"

    def go_to_codes_links(self):
        links_list = self.browser.find_elements(*CustomPageslocators.CODES_LIST)
        for i in links_list:
            code = i.text
            i.click()
            assert code in self.browser.current_url, f"Wrong status code page - {code}"
            self.browser.back()

    def upload_file(self, timeout=3):
        WebDriverWait(self.browser, timeout).until(ex.element_to_be_clickable(CustomPageslocators.CHOOSE_FILE_FIELD))
        file = "Screenshot_560.png"
        self.browser.find_element(*CustomPageslocators.CHOOSE_FILE_FIELD).send_keys(os.path.join(os.getcwd(), file))
        uploaded_message = self.browser.find_element(*CustomPageslocators.UPLOADED_MESSAGE).text
        assert file in uploaded_message, "No file or wrong file uploaded"

    def download_file(self, timeout=3):
        WebDriverWait(self.browser, timeout).until(ex.presence_of_element_located(CustomPageslocators.DOWNLOAD_BUTTON_PRIMARY))
        self.browser.find_element(*CustomPageslocators.DOWNLOAD_BUTTON_PRIMARY).click()
        time.sleep(12)
        download_file_directory = "C:\\Users\\Acer\\py\\seleniumv3\\downloads"  
        file_name = "img3.akspic.ru-iphone_16_pro-chernyj_titan-art-yabloko-astronomicheskij_obekt-1882x4096.png"
        downloaded_file_path = os.path.join(download_file_directory, file_name)
        assert os.path.exists(downloaded_file_path), "No file or wrong file downloaded"

    def download_files(self, timeout=3):
        WebDriverWait(self.browser, timeout).until(ex.visibility_of_element_located(CustomPageslocators.FILE_DOWNLOADER_TITLE), message="No element")
        files = self.browser.find_elements(*CustomPageslocators.DOWNLOAD_LINKS)
        time.sleep(5)
        for i in files:
            print(i.text)
            downloaded_file_name = i.text
            i.click()
            time.sleep(3)
            download_file_directory = "C:\\Users\\Acer\\py\\seleniumv3\\downloads"  
            file_name = downloaded_file_name
            downloaded_file_path = os.path.join(download_file_directory, file_name)
            assert os.path.exists(downloaded_file_path), "No file or wrong file downloaded"

    def clear_expectations(self, timeout = 30):
        assert self.element_is_not_present(*CustomPageslocators.TEXT_DISSAPEAR), "Text is still visible"
        WebDriverWait(self.browser, timeout).until(ex.visibility_of_element_located(CustomPageslocators.EMERGE_TEXT))
        assert self.is_element_present(*CustomPageslocators.EMERGE_TEXT), "Text didn't present"
        WebDriverWait(self.browser, timeout).until(ex.element_to_be_clickable(CustomPageslocators.TIMER_ENABLED_BUTTON))
        assert self.button_is_clicable(*CustomPageslocators.TIMER_ENABLED_BUTTON), "Button not clicable"
        self.handle_alert()
        self.browser.find_element(*CustomPageslocators.TRY_IT_BUTTON).click()
        assert self.button_is_not_clicable(*CustomPageslocators.TIMER_DISABLED_BUTTON), "Button si still clicable"
        
    def accept_alert_after_click_button(self, timeout = 4):
        WebDriverWait(self.browser, timeout).until(ex.element_to_be_clickable(CustomPageslocators.ALERT_BUTTON))
        self.browser.find_element(*CustomPageslocators.PROMT_BUTTON).click()
        self.switch_to_alert_send_text_and_accept()
        alert_closed = WebDriverWait(self.browser, timeout).until_not(ex.alert_is_present())
        assert not alert_closed, "Alert is still present"
