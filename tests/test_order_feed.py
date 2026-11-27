
import allure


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
