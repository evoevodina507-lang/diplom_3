
import pytest
import requests
import uuid

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from constants import (
    BASE_URL,
    REGISTER_ENDPOINT,
    DELETE_USER_ENDPOINT
)
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="choose browser: chrome or firefox"
    )


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        browser_driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        browser_driver = webdriver.Firefox(options=options)

    else:
        raise ValueError(f"Browser {browser} is not supported")

    browser_driver.get(BASE_URL)

    yield browser_driver

    browser_driver.quit()


@pytest.fixture(scope="function")
def user():
    email = f"test_{uuid.uuid4().hex}@yandex.ru"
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
