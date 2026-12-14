import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains

TIMEOUT = 10


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # 10 секунд ожидания

    @property
    def url(self):
        return self.driver.current_url

    @allure.step("Открытие страницы")
    def open(self):
        self.driver.get(self.URL)

    @allure.step("скролл до элемента c локатором: {locator}")
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        return element

   
    def _wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    
    def _wait_for_element_to_be_clickable(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Проверка наличия элемента c локатором: {locator}")
    def is_element_present(self, locator, timeout=TIMEOUT):
        try:
            self._wait_for_element(locator, timeout)
            return True
        except TimeoutException:
            return False

    @allure.step("Найти элемент")
    def find_element(self, locator):

        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Клик по элементу c локатором: {locator}")
    def click_element(self, locator, timeout=TIMEOUT):
        self._wait_for_element(locator, timeout)
        self._wait_for_element_to_be_clickable(locator, timeout).click()

    @allure.step("Клик по левой части элемента c локатором: {locator}")
    def click_element_left_side(self, locator, timeout=TIMEOUT):
        element = self.scroll_to_element(locator)
        self._wait_for_element(locator, timeout)
        ActionChains(self.driver).move_to_element_with_offset(
            element, -element.size["width"] // 4, 0
        ).click().perform()
        return element

    @allure.step("Ввод текста в элемент c локатором: {locator}")
    def send_keys_to_element(self, locator, keys, timeout=TIMEOUT):
        element = self._wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(keys)

    @allure.step("Получение текста из элемента c локатором: {locator}")
    def get_text(self, locator, timeout=TIMEOUT):
        return self._wait_for_element(locator, timeout).text

    @allure.step("Ожидание, что URL содержит: {url_part}")
    def wait_for_url_contains(self, url_part):
        self.wait.until(EC.url_contains(url_part))

    @allure.step("Переключение на последнюю открытую вкладку")
    def switch_to_last_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Скролл до невидимого элемента")
    def scroll_to_hidden_element(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element