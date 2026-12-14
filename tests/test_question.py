import allure
import pytest
from data.data import FAQ_DATA


class TestQuestion:

    @allure.title("Проверка ответа на вопрос №{index}: {question}")
    @pytest.mark.parametrize("index, question,expected_answer", FAQ_DATA)
    def test_answers(self, main_page, index, question, expected_answer):
        main_page.click_question(index)
        
        assert main_page.get_answer_text(index) == expected_answer


    