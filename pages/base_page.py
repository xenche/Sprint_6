import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver


class BasePage:

    def __init__(self, driver: WebDriver, timeout: int = 10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    @allure.step('Открываем страницу по URL')
    def open(self, url: str) -> None:
        self.driver.get(url)

    @allure.step('Находим элемент на странице')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Находим все элементы на странице')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step('Ждем появления элемента на странице')
    def wait_for_element(self, locator, timeout: int = None):
        if timeout is None:
            timeout = self.timeout
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))

    @allure.step('Ждем, пока элемент станет кликабельным')
    def wait_for_element_clickable(self, locator, timeout: int = None):
        if timeout is None:
            timeout = self.timeout
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step('Ждем, пока элемент станет видимым')
    def wait_for_element_visible(self, locator, timeout: int = None):
        if timeout is None:
            timeout = self.timeout
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Кликаем по элементу')
    def click(self, locator) -> None:
        element = self.wait_for_element_clickable(locator)
        element.click()

    @allure.step('Вводим текст в поле')
    def send_keys(self, locator, text: str) -> None:
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Получаем текст элемента')
    def get_text(self, locator) -> str:
        element = self.wait_for_element(locator)
        return element.text

    @allure.step('Проверяем, присутствует ли элемент на странице')
    def is_element_present(self, locator) -> bool:
        try:
            self.driver.find_element(*locator)
            return True
        except:
            return False

    @allure.step('Скроллим страницу к элементу')
    def scroll_to_element(self, locator) -> None:
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step('Скроллим страницу в самый низ')
    def scroll_to_bottom(self) -> None:
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

    @allure.step('Получаем количество открытых окон')
    def get_window_handles_count(self) -> int:
        return len(self.driver.window_handles)

    @allure.step('Ждём открытия нового окна')
    def wait_for_new_window(self, expected_count: int = 2, timeout: int = 5) -> None:
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: len(d.window_handles) >= expected_count)

    @allure.step('Переключаемся на окно по индексу')
    def switch_to_window(self, index: int) -> None:
        self.driver.switch_to.window(self.driver.window_handles[index])

    @allure.step('Получаем текущий URL')
    def get_current_url(self) -> str:
        return self.driver.current_url

    @allure.step('Ожидаем загрузки страницы Яндекса')
    def wait_for_ya_page(self, timeout: int = 20) -> None:
        WebDriverWait(self.driver, timeout).until(EC.url_contains("ya.ru"))
