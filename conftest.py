import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from pages.main_page import MainPage
from pages.order_page import OrderPage


@pytest.fixture(scope="function")
def driver():
    options = webdriver.FirefoxOptions()
    
    driver = webdriver.Firefox(
        service=Service(),
        options=options
    )
    driver.implicitly_wait(10)
    driver.maximize_window()
    
    yield driver
    
    driver.quit()


@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@pytest.fixture
def order_page(driver):
    return OrderPage(driver)


@pytest.fixture(scope="function")
def open_main_page(main_page):
    main_page.open_main_page()
    main_page.scroll_to_bottom()
