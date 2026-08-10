from time import sleep

import allure
import pytest
from data.test_data import ORDER_DATA_1, ORDER_DATA_2, MAIN_PAGE_URL, YA_URL


class TestOrder:

    @allure.title('Позитивный тест на оформление заказа самоката через кнопку вверху страницы')
    @allure.description('Тест проверяет весь флоу: от нажатия кнопки «Заказать» до успешного создания заказа. Проверяет переходы по лого')
    @pytest.mark.parametrize("order_data", [ORDER_DATA_1, ORDER_DATA_2], ids=["order_set_1", "order_set_2"])
    def test_order_scooter_positive(self, driver, main_page, order_page, order_data):
        main_page.open_main_page()
        main_page.click_order_button_top()
        order_page.fill_order_form(order_data)
        assert order_page.is_success_modal_visible(), "Модальное окно успеха не появилось"
        success_message = order_page.get_success_message()
        assert "Заказ оформлен" in success_message, f"Неверное сообщение: {success_message}"
        order_page.click_view_status_button()
        main_page.click_logo_samokat()
        assert main_page.get_current_url() == MAIN_PAGE_URL, "Логотип Самоката не ведёт на главную страницу"
        
        main_page.click_logo_yandex()

        sleep(5)
        assert len(driver.window_handles) >= 2, "Новое окно не открылось"
        
        main_page.switch_to_window(1)
        current_url = main_page.get_current_url()
        assert YA_URL in current_url, f"Ожидался URL Яндекса, но открылся: {current_url}"

    @allure.title('Позитивный тест на оформление заказа самоката через кнопку внизу страницы')
    @allure.description('Тест проверяет весь флоу: от нажатия кнопки «Заказать» до успешного создания заказа. Проверяет точку входа через нижнюю кнопку «Заказать»')
    @pytest.mark.parametrize("order_data", [ORDER_DATA_1, ORDER_DATA_2], ids=["order_set_1_bottom", "order_set_2_bottom"])
    def test_order_scooter_from_bottom_button(self, driver, main_page, order_page, order_data):
        main_page.open_main_page()
        main_page.click_order_button_bottom()
        order_page.fill_order_form(order_data)
        assert order_page.is_success_modal_visible(), "Модальное окно успеха не появилось"
        success_message = order_page.get_success_message()
        assert "Заказ оформлен" in success_message, f"Неверное сообщение: {success_message}"
