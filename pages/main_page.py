import allure
from pages.base_page import BasePage
from urls import MAIN_URL
from locators.main_locators import MainLocators



class MainPage(BasePage):
    
    URL = MAIN_URL

    @allure.step("Скролл до локатора QUESTION_BLOCK")
    def scroll_to_question_block(self):
        return self.scroll_to_element(MainLocators.QUESTION_BLOCK)
    

    @allure.step("кликнуть по вопросу с нужным индексом {index}")
    def click_question(self, index):
        locator = MainLocators.question_by_index(index)
        return self.click_element_left_side(locator)
    
    @allure.step("Получить ответ с соответствующим индексом {index}")
    def get_answer_text(self, index):
        locator = (MainLocators.answer_by_index(index))
        return self.get_text(locator)
    

    @allure.step("Проверяем видимость ответа {index}")
    def is_answer_visible(self, index):
        locator = (MainLocators.answer_by_index(index))
        return self.is_element_present(locator)
    
    @allure.step("Кликнуть по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click_element(MainLocators.YANDEX)

    @allure.step("Кликнуть по кнопке заказать вверху страницы")
    def click_head_order_button(self):   
        self.click_element(MainLocators.HEAD_ORDER_BUTTON)

    @allure.step("Кликнуть по кнопке заказать внизу страницы")
    def click_down_order_button(self):
        self.click_element(MainLocators.DOUN_ORDER_BUTTON)
    
        
    
    