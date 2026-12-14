import allure
import pytest
from data.data import ORDER_DATA


class TestOrder:
    
    @allure.title("Позитивный сценарий заказа с двумя наборами данных и разными точками входа")
    @pytest.mark.parametrize("order_data", ORDER_DATA)
    def test_order_scooter_success(self, main_page, order_page, order_data):
    
        main_page.scroll_to_element(order_data["order_button"])
        main_page.click_element(order_data["order_button"])

        # Заполняем первую страницу формы заказа
        order_page.fill_first_step(order_data)

        # Заполняем вторую страницу формы
        order_page.fill_second_step(order_data)

        # Проверяем, что появилось всплывающее окно "Заказ оформлен"
        assert order_page.is_order_received(), "Окно подтверждения заказа не появилось"