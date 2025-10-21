from selenium.webdriver.common.by import By

class MainPageLocators():
    RU_LINK = (By.CSS_SELECTOR, "#js-link-box-ru")
    SEARCH_FIELD = (By.CSS_SELECTOR, "#searchInput")
    LOGO_LINK = (By.XPATH, "//h1[@id='courses']")
    LOGO_LINK2 = (By.XPATH, "//h1[contains(text(), ' What do you want to learn today?')]")
    LOGO_LINK3 = (By.XPATH, "//a[@href='/courses/8-introduction-to-java']")
    PYTHON_NAV_LINK = (By.XPATH, '//a[text()="Python "]')
    SEARCH_BUTTON = (By.CSS_SELECTOR, 'fieldset button[type="submit"]')
    SUGGESTION_DROPDAWN = (By.CSS_SELECTOR, "div#typeahead-suggestions div")