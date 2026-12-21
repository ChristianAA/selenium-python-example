from selenium.webdriver.common.by import By


class SearchPageLocators:
    SEARCH_INPUT = (By.CSS_SELECTOR, "textarea[name='q']")
    RESULTS = (By.XPATH, "//*[@data-testid='mainline']//*[@data-testid='result']")
