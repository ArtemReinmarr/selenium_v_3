import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException, ElementClickInterceptedException, TimeoutException, NoAlertPresentException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ex
from selenium.webdriver.common.alert import Alert

class BasePage():
    def __init__(self, browser, url, timeout=4):
        self.browser = browser
        self.url = url
        self.browser.implicitly_wait(timeout)

    def open(self):
        self.browser.get(self.url)

    def is_element_present(self, by, locator):
        try:
            WebDriverWait(self.browser, timeout=4).until(ex.visibility_of_element_located((by, locator))) 
            self.browser.find_element(by, locator)
        except (NoSuchElementException, TimeoutException):
            return False
        return True  

    def element_is_not_present(self, by, locator, timeout=30):
        try:
            WebDriverWait(self.browser, timeout).until(ex.invisibility_of_element_located((by, locator)))
        except TimeoutException:
            return False
        return True
    
    def button_is_clicable(self, by, locator, timeout=5):
        try:
            WebDriverWait(self.browser, timeout).until(ex.element_to_be_clickable((by, locator)))
        except TimeoutException:
            return False
        except NoSuchElementException:
            return False
        except ElementNotInteractableException:
            return False
        except ElementClickInterceptedException:
            return False
        return True
    
    
    def handle_alert(self):
        try:
            # Явно ожидаем, если алерт появится
            WebDriverWait(self.browser, 3).until(ex.alert_is_present())
            alert = Alert(self.browser)
            alert.accept()  # Принять алерт (можно использовать alert.dismiss() для отклонения)
            print("Alert was accepted")
        except TimeoutException:
        # Время истекло, но алерт не появился
            print("No alert appeared within the timeout.")
        except NoAlertPresentException:
            print("No alert present")

    def button_is_not_clicable(self, by, locator, timeout=6):
        try:
            WebDriverWait(self.browser, timeout).until_not(ex.element_to_be_clickable((by, locator)))
        except TimeoutException:
            return False
        except NoSuchElementException:
            return False
        except ElementNotInteractableException:
            return False
        except ElementClickInterceptedException:
            return False
        return True
    
    def switch_to_alert_accept(self, timeout=4):
        WebDriverWait(self.browser, timeout).until(ex.alert_is_present())
        alert = self.browser.switch_to.alert
        print(alert.text)
        alert.accept()

    def switch_to_alert_dismiss(self, timeout=4):
        WebDriverWait(self.browser, timeout).until_not(ex.alert_is_present())
        alert = self.browser.switch_to.alert
        print(alert.text)
        alert.dismiss()

    def switch_to_alert_send_text_and_accept(self, timeout=4):
        WebDriverWait(self.browser, timeout).until(ex.alert_is_present())
        alert = self.browser.switch_to.alert
        print(alert.text)
        alert.send_keys("Privet lunatikam!")
        alert.accept()
        
    def click_to_element(self, by, locator):
        self.browser.find_element(by, locator).click()

    