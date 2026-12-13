import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from locators.main_locators import MainLocators
from pages.order_page import OrderPage


class TestOrder:
    @allure.feature("Оформление заказа")
    @allure.title("Позитивный сценарий заказа с двумя наборами данных и разными точками входа")
    
    @pytest.mark.parametrize("order_button, name, last_name, address, station, phone, period, color",
        [(MainLocators.HEAD_ORDER_BUTTON,  # Кнопка "Заказать" вверху страницы
                "Ирина","Сергеева", "ул. Первомайская, д. 20", "Киевская","+79261144233","сутки","black",),
            (MainLocators.DOUN_ORDER_BUTTON,  # Кнопка "Заказать" внизу страницы 
                "Анна","Смирнова","пр-т Измайлосквий, д. 15","Первомайская","89154445656","двое суток","grey")])
    
    def test_order_scooter_success(self,main_page,order_page,order_button,name,last_name,address,station,phone,period,color):
        # Скроллим до кнопки "Заказать" и кликаем по ней
        main_page.scroll_to_element(order_button)
        main_page.click_element(order_button)

        #  Заполняем первую страницу формы заказа
        order_page.fill_first_step(name, last_name, address, station, phone)

        # Заполняем вторую страницу формы 
        order_page.fill_second_step(period, color)

        # Проверяем, что появилось всплывающее окно "Заказ оформлен"
        assert order_page.is_order_received(), "Окно подтверждения заказа не появилось"