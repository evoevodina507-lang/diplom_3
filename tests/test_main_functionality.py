
import allure

from pages.main_page import MainPage


@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.title("Проверка перехода по клику на «Конструктор»")
    def test_click_constructor(self, driver):
        main_page = MainPage(driver)

        main_page.click_constructor()

        assert main_page.is_constructor_opened()

    @allure.title("Проверка открытия модального окна с деталями ингредиента")
    def test_open_ingredient_modal(self, driver):
        main_page = MainPage(driver)

        main_page.click_ingredient()

        assert main_page.is_modal_opened()

    @allure.title("Проверка закрытия модального окна по крестику")
    def test_close_modal(self, driver):
        main_page = MainPage(driver)

        main_page.click_ingredient()
        main_page.close_modal()

        assert main_page.is_modal_closed()

    @allure.title("Проверка увеличения счетчика ингредиента")
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)

        main_page.add_ingredient_to_order()

        counter = main_page.get_ingredient_counter()

        assert counter >= 1, (
            f"Счетчик не увеличился. "
            f"Текущее значение: {counter}"
        )
