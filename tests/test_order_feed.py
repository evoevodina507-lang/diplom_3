
import allure
import pytest
import requests
import time

from constants import (
    REGISTER_ENDPOINT,
    DELETE_USER_ENDPOINT
)
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@pytest.fixture(scope="function")
def user():
    email = f"test_{int(time.time())}@yandex.ru"
    password = "password123"
    name = "TestUser"

    response = requests.post(
        REGISTER_ENDPOINT,
        json={
            "email": email,
            "password": password,
            "name": name
        }
    )

    assert response.status_code == 200, (
        f"Не удалось создать пользователя: {response.text}"
    )

    token = response.json()["accessToken"]

    yield {
        "email": email,
        "password": password
    }

    requests.delete(
        DELETE_USER_ENDPOINT,
        headers={"Authorization": token}
    )


@pytest.fixture
def logged_in_user(driver, user):
    main_page = MainPage(driver)

    main_page.login_user(
        user["email"],
        user["password"]
    )

    return main_page


@pytest.fixture
def order_feed_page(driver):
    return OrderFeedPage(driver)


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title(
        "Проверка увеличения счетчика «Выполнено за всё время»"
    )
    def test_total_orders_increases(
        self,
        logged_in_user,
        order_feed_page
    ):
        main_page = logged_in_user

        main_page.click_order_feed()

        initial_count = order_feed_page.get_total_orders()

        main_page.open_home_page()

        main_page.create_order()
        main_page.close_order_modal()

        main_page.open_order_feed_page()

        new_count = order_feed_page.get_total_orders()

        assert new_count > initial_count

    @allure.title(
        "Проверка увеличения счетчика «Выполнено за сегодня»"
    )
    def test_today_orders_increases(
        self,
        logged_in_user,
        order_feed_page
    ):
        main_page = logged_in_user

        main_page.click_order_feed()

        initial_count = order_feed_page.get_today_orders()

        main_page.open_home_page()

        main_page.create_order()
        main_page.close_order_modal()

        main_page.open_order_feed_page()

        new_count = order_feed_page.get_today_orders()

        assert new_count > initial_count

    @allure.title(
        "Проверка появления номера заказа в разделе «В работе»"
    )
    def test_order_number_in_progress(
        self,
        logged_in_user,
        order_feed_page
    ):
        main_page = logged_in_user

        main_page.open_home_page()

        order_number = main_page.create_order()

        main_page.close_order_modal()

        main_page.open_order_feed_page()

        in_progress_number = (
            order_feed_page.get_in_progress_order_number()
        )

        assert order_number in in_progress_number
