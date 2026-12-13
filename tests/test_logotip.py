import allure
import pytest
from locators.main_locators import MainLocators
from pages.main_page import MainPage
from pages.base_page import BasePage
from pages.order_page import OrderPage
from locators.main_locators import MainLocators
from urls import MAIN_URL

@allure.feature("Проверка логотипов")
class TestLogotip:

    @allure.feature("Переход по логотипу Яндекс")
    @allure.story("Клик по логотипу ведёт на Дзен")
    def test_logo_yandex_click(self, main_page):
        
        main_page.click_yandex_logo()
        main_page.switch_to_last_tab()
        main_page.wait_for_url_contains("dzen.ru")
        assert "dzen.ru" in main_page.driver.current_url

    @allure.feature("Переход по логотипу Самокат")
    @allure.story("Клик по логотипу ведёт на главную страницу Самоката")
    def test_logo_scooter_click(self, main_page, order_page): 
         
        main_page.click_head_order_button()
        order_page.click_scooter_button()    

        assert "qa-scooter.praktikum-services.ru" in main_page.driver.current_url