import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from urls import MAIN_URL
from locators.order_locators import OrderLocators
TIMEOUT = 10

class OrderPage(BasePage):
    URL = MAIN_URL
    @allure.step("Клик по иконке 'Самокат'")
    def click_scooter_button(self):
        self.click_element(OrderLocators.SCOOTER_ICON)

    
    @staticmethod
    def metro_station(station_name):
        return (By.XPATH, f"//div[@class='select-search__select']//*[contains(text(), '{station_name}')]")

    @allure.step("Выбрать станцию метро '{station_name}'")
    def select_metro_station(self, station_name):
        
        self.send_keys_to_element(OrderLocators.STATION_ORDER, station_name)
        station_locator = self.metro_station(station_name)
        station_element = self._wait_for_element_to_be_clickable(station_locator, timeout=15)
        station_element.click()
    
    @staticmethod
    def rental_period_option(period):
        return (By.XPATH, f'//div[@class="Dropdown-menu"]//div[text()="{period}"]')
    
    @staticmethod
    def  choose_color_checkbox(color):
        return (By.ID, color)
    
    @allure.step("Заполнить поле '*Имя'")
    def write_first_name(self, name):
        self.send_keys_to_element(OrderLocators.NAME_ORDER, name, timeout=TIMEOUT)

    @allure.step("Ввести фамилию: '{last_name}'")
    def write_last_name(self, last_name):
        self.send_keys_to_element(OrderLocators.FAMILY_ORDER, last_name)

    @allure.step("Ввести адрес: '{address}'")
    def write_address(self, address):
        self.send_keys_to_element(OrderLocators.ADRESS_ORDER, address)

    @allure.step("Ввести телефон: '{phone}'")
    def write_phone(self, phone):
        self.send_keys_to_element(OrderLocators.PHONE_ORDER, phone)

    @allure.step("Кликнуть по кнопке 'Далее'")
    def click_next_button(self):

        self.click_element(OrderLocators.THEN_BUTTON)

    @allure.step("Заполнить первую страницу заказа и нажать 'Далее'")
    def fill_first_step(self, order_data):
        self.write_first_name(order_data["name"])
        self.write_last_name(order_data["last_name"])
        self.write_address(order_data["address"])
        self.select_metro_station(order_data["station"])
        self.write_phone(order_data["phone"])
        self.click_next_button()

    @allure.step("Выбрать дату доставки(сегодня)")
    def choose_date(self):
        self.click_element(OrderLocators.WHEN_TO_DELIVER)
        self.click_element(OrderLocators.TODAY_DATE)

    @allure.step("Выбрать период аренды")
    def choose_period(self, period):
        self.click_element(OrderLocators.RENTAL_PERIOD_INPUT_FIELD)
        self.click_element(self.rental_period_option(period))

    @allure.step("Выбрать цвет самоката: '{color}'")
    def choose_color(self, color):
        self.click_element(self.choose_color_checkbox(color))

    @allure.step("Нажать на кнопку 'Заказать'")
    def click_order_button(self):
        self.click_element(OrderLocators.ORDER_BUTTON)

    @allure.step("Нажать на кнопку 'Да'")
    def click_button_yes(self):    
        self.click_element(OrderLocators.YES)

    @allure.step("Заполнить вторую страницу заказа и нажать 'Заказать'")
    def fill_second_step(self, order_data):
        self.choose_date()
        self.choose_period(order_data["period"])
        self.choose_color(order_data["color"])
        self.click_order_button()
        self.click_button_yes()

    @allure.step("Проверяем, что появилась надпись 'Заказ оформлен'")
    def is_order_received(self):
        return self.is_element_present(OrderLocators.ORDER_RECEIVED)



