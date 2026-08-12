import allure
import pytest
from data.test_data import EXPECTED_ANSWERS


@pytest.mark.usefixtures("open_main_page")
class TestFaq:

    @allure.title('Проверка вопросов в FAQ')
    @allure.description('Тест проверяет раскрытие вопросов и текст ответов')
    @pytest.mark.parametrize("question_number", list(EXPECTED_ANSWERS.keys()))
    def test_faq_questions(self, main_page, question_number):
        main_page.click_faq_question_by_index(question_number)
        assert main_page.is_faq_answer_visible_by_number(question_number), f"Ответ на вопрос {question_number} не открылся"
        answer_text = main_page.get_faq_answer_text_by_number(question_number)
        assert answer_text == EXPECTED_ANSWERS[question_number], f"Текст ответа на вопрос {question_number} не совпадает. Ожидалось: '{EXPECTED_ANSWERS[question_number]}', получено: '{answer_text}'"
