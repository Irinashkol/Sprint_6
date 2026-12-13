from selenium.webdriver.common.by import By

class OrderLocators:
# иконка Самокат на странице заказа
    SCOOTER_ICON = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter') and @href = '/']")
    
    # поле "Имя"
    NAME_ORDER = (By.XPATH, "//input[@placeholder = '* Имя']" )

    # поле "Фамилия"
    FAMILY_ORDER = (By.XPATH, "//input[@placeholder = '* Фамилия']" )

    # поле "Адрес куда привезти заказ"
    ADRESS_ORDER = (By.XPATH, "//input[@placeholder = '* Адрес: куда привезти заказ']" )

    # поле "Станция метро"
    STATION_ORDER = (By.XPATH, "//input[@placeholder = '* Станция метро']" )

    # поле "Телефон"
    PHONE_ORDER = (By.XPATH, "//input[@placeholder = '* Телефон: на него позвонит курьер']" )

    # кнопка "Далее" в заказе
    THEN_BUTTON = (By.XPATH, "//button[normalize-space()='Далее']")

    # поле "Когда привезти самокат"
    WHEN_TO_DELIVER = (By.XPATH, "//input[@placeholder = '* Когда привезти самокат']" )
    TODAY_DATE = (By.XPATH, "//div[contains(@class, 'react-datepicker__day--today')]")

    # поле "Срок аренды"
    RENTAL_PERIOD_INPUT_FIELD = (By.XPATH, "//div[@class='Dropdown-placeholder']")
    RENTAL_PERIOD = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and normalize-space(text())='{}']")

    #  цвет самоката
    COLOR_SCOOTER_BLACK = (By.ID, "black")
    COLOR_SCOOTER_GREY = (By.ID, "grey")

    # кнопка "Заказать" в конце формы заказа
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[normalize-space()='Заказать']")
    

    # кнопка "Да" для подтверждения заказа
    YES = (By.XPATH, "//button[normalize-space()='Да']")

    # подтверждение удачного заказа, текст "Заказ оформлен"
    ORDER_RECEIVED = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]")