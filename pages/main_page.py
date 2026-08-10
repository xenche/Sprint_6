import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Открываем главную страницу')
    def open_main_page(self) -> None:
        self.open(MainPageLocators.URL)

    @allure.step('Скролл до самого низа')
    def scroll_to_bottom(self) -> None:
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

    @allure.step('Нажимаем кнопку "Заказать" вверху страницы')  
    def click_order_button_top(self) -> None:
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_TOP)
        self.click(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step('Нажимаем кнопку "Заказать" внизу страницы')
    def click_order_button_bottom(self) -> None:
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
        self.click(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step('Нажимаем на логотип Самоката')
    def click_logo_samokat(self) -> None:
        self.click(MainPageLocators.LOGO_SAMOKAT)

    @allure.step('Нажимаем на логотип Яндекса')
    def click_logo_yandex(self) -> None:
        self.click(MainPageLocators.LOGO_YANDEX)

    @allure.step('Нажимаем а конкретный вопрос в FAQ по номеру')
    def click_faq_question_by_index(self, question_number: int) -> None:
        locators = {
            1: MainPageLocators.FAQ_QUESTION_1,
            2: MainPageLocators.FAQ_QUESTION_2,
            3: MainPageLocators.FAQ_QUESTION_3,
            4: MainPageLocators.FAQ_QUESTION_4,
            5: MainPageLocators.FAQ_QUESTION_5,
            6: MainPageLocators.FAQ_QUESTION_6,
            7: MainPageLocators.FAQ_QUESTION_7,
            8: MainPageLocators.FAQ_QUESTION_8,
        }
        if question_number in locators:
            self.click(locators[question_number])

    @allure.step('Получаем текст ответа на конкретный вопрос FAQ по номеру')
    def get_faq_answer_text_by_number(self, question_number: int) -> str:
        locators = {
            1: MainPageLocators.FAQ_ANSWER_1,
            2: MainPageLocators.FAQ_ANSWER_2,
            3: MainPageLocators.FAQ_ANSWER_3,
            4: MainPageLocators.FAQ_ANSWER_4,
            5: MainPageLocators.FAQ_ANSWER_5,
            6: MainPageLocators.FAQ_ANSWER_6,
            7: MainPageLocators.FAQ_ANSWER_7,
            8: MainPageLocators.FAQ_ANSWER_8,
        }
        if question_number in locators:
            element = self.find_element(locators[question_number])
            return element.text
        return ""

    @allure.step('Проверяем, виден ли ответ на конкретный вопрос FAQ по номеру')
    def is_faq_answer_visible_by_number(self, question_number: int) -> bool:
        locators = {
            1: MainPageLocators.FAQ_ANSWER_1,
            2: MainPageLocators.FAQ_ANSWER_2,
            3: MainPageLocators.FAQ_ANSWER_3,
            4: MainPageLocators.FAQ_ANSWER_4,
            5: MainPageLocators.FAQ_ANSWER_5,
            6: MainPageLocators.FAQ_ANSWER_6,
            7: MainPageLocators.FAQ_ANSWER_7,
            8: MainPageLocators.FAQ_ANSWER_8,
        }
        if question_number in locators:
            element = self.find_element(locators[question_number])
            return element.is_displayed()
        return False

    @allure.step('Получаем количество открытых окон')
    def get_window_handles_count(self) -> int:
        return len(self.driver.window_handles)

    @allure.step('Переключаемся на окно по индексу')
    def switch_to_window(self, index: int) -> None:
        self.driver.switch_to.window(self.driver.window_handles[index])

    @allure.step('Получаем текущий URL')
    def get_current_url(self) -> str:
        return self.driver.current_url
