import allure
from urls import MAIN_URL

class TestLogotip:

    @allure.title("Переход по логотипу Яндекс")
    def test_logo_yandex_click(self, main_page):
        
        main_page.click_yandex_logo()
        main_page.switch_to_last_tab()
        main_page.wait_for_url_contains("dzen.ru")
        assert "dzen.ru" in main_page.url

    @allure.title("Переход по логотипу Самокат")
    def test_logo_scooter_click(self, main_page, order_page): 
         
        main_page.click_head_order_button()
        order_page.click_scooter_button()    

        assert "qa-scooter.praktikum-services.ru" in main_page.url