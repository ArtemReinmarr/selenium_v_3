import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ex
from .base_page import BasePage
from .locators import CustomPageslocators
from .links import WikiLinks
import time
import os
import pickle
from selenium.webdriver.support.select import Select
from selenium.webdriver import Keys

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

    def login_and_save_cookies(self):
        self.is_element_present(*CustomPageslocators.LOGIN_EMAIL_FIELD)
        self.browser.find_element(*CustomPageslocators.LOGIN_EMAIL_FIELD).send_keys("autoc2heck@gmail.com")
        self.is_element_present(*CustomPageslocators.LOGIN_PASSWORD_FIELD)
        self.browser.find_element(*CustomPageslocators.LOGIN_PASSWORD_FIELD).send_keys("w%P3ufviw!H$sLQ")
        self.is_element_present(*CustomPageslocators.LOGIN_SUBMIT_BUTTON)
        self.browser.find_element(*CustomPageslocators.LOGIN_SUBMIT_BUTTON).click()
        with open(os.path.join(os.getcwd(), "cookies/cookies.pkl"), "wb") as file:
            pickle.dump(self.browser.get_cookies(), file)
        time.sleep(3)
        download_file_directory = "C:\\Users\\Acer\\py\\seleniumv3\\cookies"  
        file_name = "cookies.pkl"
        downloaded_file_path = os.path.join(download_file_directory, file_name)
        assert os.path.exists(downloaded_file_path), "No file or wrong file downloaded"

    def login_with_cookies(self):
        self.is_element_present(*CustomPageslocators.LOGIN_EMAIL_FIELD)
        self.browser.delete_all_cookies()
        with open(os.path.join(os.getcwd(), "cookies/cookies.pkl"), "rb") as file:
            cookies = pickle.load(file)
        for cookie in cookies:
            self.browser.add_cookie(cookie)
        self.browser.refresh()
        WebDriverWait(self.browser, timeout=4).until(ex.url_to_be("https://www.freeconferencecall.com/profile"))
        assert "login" not in self.browser.current_url, "User not logged in"
    
    def add_cookie(self):
        self.browser.get_cookies()
        self.browser.add_cookie({"name": "username", "value": "user123"})
        self.browser.refresh()
        assert self.browser.get_cookie("username")["value"] == "user123", "Cookie not added"
        
    def delete_cookie(self):
        self.browser.get_cookies()
        self.browser.delete_cookie("country_code")
        self.browser.refresh()
        for i in self.browser.get_cookies():
            if "country_code" in i.values():
                a = False
            else:
                a = True
        assert a, "No value"

    def basket_cookies(self):
        self.is_element_present(*CustomPageslocators.ADD_TO_BASKET_BUTTON)
        self.browser.find_element(*CustomPageslocators.ADD_TO_BASKET_BUTTON).click()
        self.is_element_present(*CustomPageslocators.VIEW_BASKET_BUTTON)
        self.browser.find_element(*CustomPageslocators.VIEW_BASKET_BUTTON).click()
        WebDriverWait(self.browser, timeout=4).until(ex.url_contains("basket"))
        assert self.browser.find_element(*CustomPageslocators.INPUT_BASKET_FIELD).get_attribute("value") == "1", "No book in basket"
        with open(os.path.join(os.getcwd(), "cookies/cookie.pkl"), "wb") as file:
            pickle.dump(self.browser.get_cookies(), file)
        time.sleep(3)
        download_file_directory = "C:\\Users\\Acer\\py\\seleniumv3\\cookies"  
        file_name = "cookie.pkl"
        downloaded_file_path = os.path.join(download_file_directory, file_name)
        assert os.path.exists(downloaded_file_path), "No file or wrong file downloaded"
        print(self.browser.get_cookies())
        self.browser.find_element(*CustomPageslocators.INPUT_BASKET_FIELD).clear()
        self.browser.find_element(*CustomPageslocators.INPUT_BASKET_FIELD).send_keys("0")
        self.browser.find_element(*CustomPageslocators.BASKET_UPDATE_BUTTON).click()
        assert self.is_element_present(*CustomPageslocators.EMPTY_BASKET_TEXT), "No empty basket text"
        self.browser.delete_all_cookies()
        self.browser.refresh()
        print(self.browser.get_cookies())
        with open(os.path.join(os.getcwd(), "cookies/cookie.pkl"), "rb") as file:
            cookies = pickle.load(file)
        for cookie in cookies:
            self.browser.add_cookie(cookie)
        self.browser.refresh()
        print(self.browser.get_cookies())
        print("77777777")
        assert self.is_element_present(*CustomPageslocators.INPUT_BASKET_FIELD), "No basket data in cookies"

# self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", self.browser.find_element(*CustomPageslocators.FOUR_CHECKBOX)) - проскролить нужный элемент в центр

    def checkboxes(self):
        self.is_element_present(*CustomPageslocators.GRID_TAB)
        self.click_to_element(*CustomPageslocators.GRID_TAB)
        self.is_element_present(*CustomPageslocators.FOUR_CHECKBOX)
        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", self.browser.find_element(*CustomPageslocators.FOUR_CHECKBOX))
        self.click_to_element(*CustomPageslocators.FOUR_CHECKBOX)
        self.click_to_element(*CustomPageslocators.FIVE_CHECKBOX)
        assert "active" in self.browser.find_element(*CustomPageslocators.FOUR_CHECKBOX).get_attribute("class"), "Four checkbox is not active"
        assert "active" in self.browser.find_element(*CustomPageslocators.FIVE_CHECKBOX).get_attribute("class"), "Five checkbox is not active"
        self.click_to_element(*CustomPageslocators.FOUR_CHECKBOX)
        self.click_to_element(*CustomPageslocators.FIVE_CHECKBOX)
        assert "active" not in self.browser.find_element(*CustomPageslocators.FOUR_CHECKBOX).get_attribute("class"), "Four checkbox is still active"
        assert "active" not in self.browser.find_element(*CustomPageslocators.FIVE_CHECKBOX).get_attribute("class"), "Five checkbox is still active"

        
    def select(self):
        self.is_element_present(*CustomPageslocators.SELECT_FIELD)
        dropdown = Select(self.browser.find_element(*CustomPageslocators.SELECT_FIELD))
        dropdown.select_by_visible_text("Option 2")
        assert self.browser.find_element(*CustomPageslocators.OPTION_2).is_selected(), "No field selected"

    def keyboard(self): 
        self.is_element_present(*CustomPageslocators.KEY_PRESS_INPUT_FIELD)
        self.browser.find_element(*CustomPageslocators.KEY_PRESS_INPUT_FIELD).send_keys("I'll be back")
        self.browser.find_element(*CustomPageslocators.KEY_PRESS_INPUT_FIELD).send_keys(Keys.CONTROL + "A")
        self.browser.find_element(*CustomPageslocators.KEY_PRESS_INPUT_FIELD).send_keys(Keys.BACKSPACE)
        assert self.browser.find_element(*CustomPageslocators.KEY_PRESS_INPUT_FIELD).get_attribute("value") == "", "Input field isn't empty"

    def new_select(self): 
        self.is_element_present(*CustomPageslocators.NEW_SELECT)
        self.browser.find_element(*CustomPageslocators.NEW_SELECT).click()
        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", self.browser.find_element(*CustomPageslocators.PROF_OPTION))
        self.browser.find_element(*CustomPageslocators.PROF_OPTION).click()
        assert "Prof." in self.browser.find_element(*CustomPageslocators.NEW_INPUT).text, "No selected text in dropdown"

# setTimeout(function() { debugger; }, 5000); - включит отложенный старт дебаг-режима в devtools


    def multiselect(self):
        self.is_element_present(*CustomPageslocators.MULTISELECT_INPUT)
        self.browser.find_element(*CustomPageslocators.MULTISELECT_INPUT).send_keys("Green")
        self.browser.find_element(*CustomPageslocators.MULTISELECT_INPUT).send_keys(Keys.ENTER)
        self.browser.find_element(*CustomPageslocators.MULTISELECT_INPUT).send_keys("Black")
        self.browser.find_element(*CustomPageslocators.MULTISELECT_INPUT).send_keys(Keys.ENTER)
        labels_elements = self.browser.find_elements(*CustomPageslocators.MULTISELECT_LABEL)
        labels = [i.text for i in labels_elements]
        assert "Green" in labels and "Black" in labels
        
        