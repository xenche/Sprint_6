import allure
import pytest


class TestFaq:

    EXPECTED_ANSWERS = {
        1: "Сутки — 400 рублей. Оплата курьеру — наличными или картой.",
        2: "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.",
        3: "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.",
        4: "Только начиная с завтрашнего дня. Но скоро станем расторопнее.",
        5: "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.",
        6: "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
        7: "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.",
        8: "Да, обязательно. Всем самокатов! И Москве, и Московской области.",
    }

    @pytest.fixture(autouse=True)
    def open_main_page(self, main_page):
        main_page.open_main_page()
        main_page.scroll_to_bottom()
        yield

    @allure.title('Проверка первого вопроса в FAQ')
    @allure.description('Тест проверяет раскрытие первого вопроса и текст ответа')
    def test_faq_question_1(self, main_page):
        main_page.click_faq_question_by_index(1)
        assert main_page.is_faq_answer_visible_by_number(1), "Ответ на первый вопрос не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(1)
        assert answer_text == self.EXPECTED_ANSWERS[1], f"Текст ответа не совпадает. Ожидалось: '{self.EXPECTED_ANSWERS[1]}', получено: '{answer_text}'"

    @allure.title('Проверка второго вопроса в FAQ')
    @allure.description('Тест проверяет раскрытие второго вопроса и текст ответа')
    def test_faq_question_2(self, main_page):
        main_page.click_faq_question_by_index(2)
        assert main_page.is_faq_answer_visible_by_number(2), "Ответ на второй вопрос не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(2)
        assert answer_text == self.EXPECTED_ANSWERS[2], f"Текст ответа не совпадает. Ожидалось: '{self.EXPECTED_ANSWERS[2]}', получено: '{answer_text}'"

    @allure.title('Проверка третьего вопроса в FAQ')
    @allure.description('Тест проверяет раскрытие третьего вопроса и текст ответа')
    def test_faq_question_3(self, main_page):
        main_page.click_faq_question_by_index(3)
        assert main_page.is_faq_answer_visible_by_number(3), "Ответ на третий вопрос не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(3)
        assert answer_text == self.EXPECTED_ANSWERS[3], f"Текст ответа не совпадает. Ожидалось: '{self.EXPECTED_ANSWERS[3]}', получено: '{answer_text}'"

    @allure.title('Проверка четвертого вопроса в FAQ')
    @allure.description('Тест проверяет раскрытие четвертого вопроса и текст ответа')
    def test_faq_question_4(self, main_page):
        main_page.click_faq_question_by_index(4)
        assert main_page.is_faq_answer_visible_by_number(4), "Ответ на четвёртый вопрос не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(4)
        assert answer_text == self.EXPECTED_ANSWERS[4], f"Текст ответа не совпадает. Ожидалось: '{self.EXPECTED_ANSWERS[4]}', получено: '{answer_text}'"

    @allure.title('Проверка пятого вопроса в FAQ')
    @allure.description('Тест проверяет раскрытие пятого вопроса и текст ответа')
    def test_faq_question_5(self, main_page):
        main_page.click_faq_question_by_index(5)
        assert main_page.is_faq_answer_visible_by_number(5), "Ответ на пятый вопрос не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(5)
        assert answer_text == self.EXPECTED_ANSWERS[5], f"Текст ответа не совпадает. Ожидалось: '{self.EXPECTED_ANSWERS[5]}', получено: '{answer_text}'"

    @allure.title('Проверка шестого вопроса в FAQ')
    @allure.description('Тест проверяет раскрытие шестого вопроса и текст ответа')
    def test_faq_question_6(self, main_page):
        main_page.click_faq_question_by_index(6)
        assert main_page.is_faq_answer_visible_by_number(6), "Ответ на шестой вопрос не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(6)
        assert answer_text == self.EXPECTED_ANSWERS[6], f"Текст ответа не совпадает. Ожидалось: '{self.EXPECTED_ANSWERS[6]}', получено: '{answer_text}'"

    @allure.title('Проверка седьмого вопроса в FAQ')
    @allure.description('Тест проверяет раскрытие седьмого вопроса и текст ответа')
    def test_faq_question_7(self, main_page):
        main_page.click_faq_question_by_index(7)
        assert main_page.is_faq_answer_visible_by_number(7), "Ответ на седьмой вопрос не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(7)
        assert answer_text == self.EXPECTED_ANSWERS[7], f"Текст ответа не совпадает. Ожидалось: '{self.EXPECTED_ANSWERS[7]}', получено: '{answer_text}'"

    @allure.title('Проверка восьмого вопроса в FAQ')
    @allure.description('Тест проверяет раскрытие восьмого вопроса и текст ответа')
    def test_faq_question_8(self, main_page):
        main_page.click_faq_question_by_index(8)
        assert main_page.is_faq_answer_visible_by_number(8), "Ответ на восьмой вопрос не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(8)
        assert answer_text == self.EXPECTED_ANSWERS[8], f"Текст ответа не совпадает. Ожидалось: '{self.EXPECTED_ANSWERS[8]}', получено: '{answer_text}'"
