
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators

from selenium.webdriver.support import expected_conditions as EC


class OrderFeedPage(BasePage):

    def get_total_orders(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                OrderFeedLocators.TOTAL_ORDERS_COUNTER
            )
        )
        return int(element.text.strip())

    def get_today_orders(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                OrderFeedLocators.TODAY_ORDERS_COUNTER
            )
        )
        return int(element.text.strip())

    def get_in_progress_order_number(self):
        return (
            self.get_text(OrderFeedLocators.IN_PROGRESS_ORDER)
            .replace("#", "")
            .strip()
        )
