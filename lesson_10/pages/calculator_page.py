import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CalculatorPage:
    """Страница калькулятора для тестирования."""

    def __init__(self, driver):
        """
        Инициализация страницы калькулятора.

        Args:
            driver (webdriver): Экземпляр драйвера Selenium.
        """
        self.driver = driver
        self.delay_input = (By.ID, "delay")
        self.button_7 = (By.XPATH, "//span[text()='7']")
        self.button_plus = (By.XPATH, "//span[text()='+']")
        self.button_8 = (By.XPATH, "//span[text()='8']")
        self.button_equals = (By.XPATH, "//span[text()='=']")
        self.result_screen = (By.CSS_SELECTOR, "div.screen")

    @allure.step("Установка задержки: {seconds} секунд")
    def set_delay(self, seconds: str) -> None:
        """
        Устанавливает задержку в калькуляторе.

        Args:
            seconds (str): Значение задержки в секундах.

        Returns:
            None
        """
        element = self.driver.find_element(*self.delay_input)
        element.clear()
        element.send_keys(seconds)

    @allure.step("Нажатие кнопки '7'")
    def click_button_7(self) -> None:
        """
        Нажимает кнопку '7' на калькуляторе.

        Returns:
            None
        """
        element = self.driver.find_element(*self.button_7)
        element.click()

    @allure.step("Нажатие кнопки '+'")
    def click_button_plus(self) -> None:
        """
        Нажимает кнопку сложения на калькуляторе.

        Returns:
            None
        """
        element = self.driver.find_element(*self.button_plus)
        element.click()

    @allure.step("Нажатие кнопки '8'")
    def click_button_8(self) -> None:
        """
        Нажимает кнопку '8' на калькуляторе.

        Returns:
            None
        """
        element = self.driver.find_element(*self.button_8)
        element.click()

    @allure.step("Нажатие кнопки '='")
    def click_equals(self) -> None:
        """
        Нажимает кнопку равно для получения результата.

        Returns:
            None
        """
        element = self.driver.find_element(*self.button_equals)
        element.click()

    @allure.step("Получение результата вычисления")
    def get_result(self) -> str:
        """
        Получает результат вычисления с экрана калькулятора.

        Returns:
            str: Текст результата на экране калькулятора.
        """
        wait = WebDriverWait(self.driver, 50)
        # 1. Ждём появления элемента
        element = wait.until(EC.visibility_of_element_located(self.result_screen))
        # 2. Ждём, пока текст станет именно "15"
        wait.until(lambda driver: element.text == "15")
        return element.text
