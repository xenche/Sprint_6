from time import sleep

import allure

from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Заполняем поле "Имя"')
    def fill_first_name(self, first_name: str) -> None:
        self.wait_for_element(OrderPageLocators.FIRST_NAME_INPUT)
        self.send_keys(OrderPageLocators.FIRST_NAME_INPUT, first_name)

    @allure.step('Заполняем поле "Фамилия"')
    def fill_last_name(self, last_name: str) -> None:
        self.wait_for_element(OrderPageLocators.LAST_NAME_INPUT)
        self.send_keys(OrderPageLocators.LAST_NAME_INPUT, last_name)

    @allure.step('Заполняем поле "Адрес"')
    def fill_address(self, address: str) -> None:
        self.wait_for_element(OrderPageLocators.ADDRESS_INPUT)
        self.send_keys(OrderPageLocators.ADDRESS_INPUT, address)

    @allure.step('Заполняем поле "Метро"')
    def fill_metro(self, metro: str) -> None:
        self.scroll_to_element(OrderPageLocators.METRO_INPUT)
        self.wait_for_element_clickable(OrderPageLocators.METRO_INPUT)
        self.click(OrderPageLocators.METRO_INPUT)
        self.send_keys(OrderPageLocators.METRO_INPUT, metro)
        self.wait_for_element(OrderPageLocators.METRO_DROPDOWN)
        self.click(OrderPageLocators.METRO_DROPDOWN)

    @allure.step('Заполняем поле "Телефон"')
    def fill_phone(self, phone: str) -> None:
        self.wait_for_element(OrderPageLocators.PHONE_INPUT)
        self.send_keys(OrderPageLocators.PHONE_INPUT, phone)

    @allure.step('Заполняем поле "Дата доставки"')
    def fill_date(self, date: str) -> None:
        self.wait_for_element(OrderPageLocators.DATE_INPUT)
        self.send_keys(OrderPageLocators.DATE_INPUT, date)
        sleep(8)

    @allure.step('Выбраем срок аренды')
    def fill_rental_period(self, period: str) -> None:
        self.wait_for_element_clickable(OrderPageLocators.RENTAL_PERIOD_DROPDOWN_ARROW)
        self.click(OrderPageLocators.RENTAL_PERIOD_DROPDOWN_ARROW)
        self.wait_for_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        options = self.find_elements(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        for i, option in enumerate(options):
            if period in option.text:
                options = self.find_elements(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
                options[i].click()
                break

    @allure.step('Выбраем чёрный цвет самоката')
    def select_color_black(self) -> None:
        self.wait_for_element_visible(OrderPageLocators.COLOR_BLACK)
        self.click(OrderPageLocators.COLOR_BLACK)

    @allure.step('Выбраем серый цвет самоката')
    def select_color_grey(self) -> None:
        self.wait_for_element_visible(OrderPageLocators.COLOR_GREY)
        self.click(OrderPageLocators.COLOR_GREY)

    @allure.step('Нажимаем кнопку "Далее" на первом шаге')
    def click_next_button(self) -> None:
        self.scroll_to_element(OrderPageLocators.NEXT_BUTTON)
        self.wait_for_element_clickable(OrderPageLocators.NEXT_BUTTON)
        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Нажимаем кнопку заказа')
    def click_order(self) -> None:
        self.scroll_to_element(OrderPageLocators.ORDER_BUTTON)
        self.wait_for_element_clickable(OrderPageLocators.ORDER_BUTTON)
        self.click(OrderPageLocators.ORDER_BUTTON)

    @allure.step('Нажимаем кнопку подтверждения заказа')
    def click_order_confirm(self) -> None:
        self.scroll_to_element(OrderPageLocators.ORDER_CONFIRM_BUTTON)
        self.wait_for_element_clickable(OrderPageLocators.ORDER_CONFIRM_BUTTON)
        self.click(OrderPageLocators.ORDER_CONFIRM_BUTTON)

    @allure.step('Проверяем, видно ли модальное окно успеха')
    def is_success_modal_visible(self) -> bool:
        try:
            modal = self.wait_for_element_visible(OrderPageLocators.SUCCESS_MODAL, timeout=10)
            return modal.is_displayed()
        except:
            return False

    @allure.step('Получаем текст сообщения об успешном заказе')
    def get_success_message(self) -> str:
        return self.get_text(OrderPageLocators.SUCCESS_MESSAGE)

    @allure.step('Нажимаем кнопку "Посмотреть статус"')
    def click_view_status_button(self) -> None:
        self.click(OrderPageLocators.VIEW_STATUS_BUTTON)

    @allure.step('Заполняем всю форму заказа данными и подтверждаем заказ')
    def fill_order_form(self, order_data: dict) -> None:
        self.fill_first_name(order_data["first_name"])
        self.fill_last_name(order_data["last_name"])
        self.fill_address(order_data["address"])
        self.fill_metro(order_data["metro"])
        self.fill_phone(order_data["phone"])
        self.click_next_button()
        self.scroll_to_element(OrderPageLocators.DATE_INPUT)
        self.fill_date(order_data["date"])
        self.fill_rental_period(order_data["rental_period"])
        
        if order_data.get("color") == "black":
            self.select_color_black()
        elif order_data.get("color") == "grey":
            self.select_color_grey()
        
        self.click_order()

        self.click_order_confirm()
