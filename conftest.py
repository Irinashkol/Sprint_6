import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.main_locators import MainLocators
from urls import MAIN_URL

@pytest.fixture(scope="function")
def driver():
    options = webdriver.FirefoxOptions()
    driver = webdriver.Firefox(options=options)
    driver.get(MAIN_URL)
    driver.maximize_window()
     # нажимаем кнопку куки, если она появилась
    try:
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(MainLocators.COOKIE_BUTTON)
        ).click()
    except TimeoutException:
        pass  # если кнопки куки нет
    yield driver          
    driver.quit()         

@pytest.fixture(scope="function")
def main_page(driver):
    return MainPage(driver)

@pytest.fixture(scope="function")
def order_page(driver):
    return OrderPage(driver)