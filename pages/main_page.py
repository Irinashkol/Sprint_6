import allure
from pages.base_page import BasePage
from urls import MAIN_URL
from locators.main_locators import MainLocators
from selenium.webdriver import ActionChains


class MainPage(BasePage):
    
    URL = MAIN_URL

    @allure.step("Скролл до локатора QUESTION_BLOCK")
    def scroll_to_question_block(self):
        return self.scroll_to_element(MainLocators.QUESTION_BLOCK)
    

    @allure.step("кликнуть по вопросу с нужным индексом {index}")
    def click_question(self, index):
        locator = (MainLocators.QUESTION[0], MainLocators.QUESTION[1].format(index))
        question = self.scroll_to_element(locator)
        self._wait_for_element(locator)
        # кликаем в левой части заголовка, где текст, — мимо картинки, иначе не получалось
        ActionChains(self.driver).move_to_element_with_offset(question, -question.size["width"] // 4, 0).click().perform()
        return question
    
    @allure.step("Получить ответ с соответствующим индексом")
    def get_answer_text(self, index):
        locator = (MainLocators.ANSWER[0], MainLocators.ANSWER[1].format(index))
        return self.find_element(locator).text
    

    @allure.step("Проверяем видимость ответа {index}")
    def is_answer_visible(self, index):
        locator = (MainLocators.ANSWER[0], MainLocators.ANSWER[1].format(index))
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
    
        
    
    