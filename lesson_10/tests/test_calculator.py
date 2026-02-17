import pytest
import allure
import chromedriver_autoinstaller
from selenium import webdriver
from lesson_10.pages.calculator_page import CalculatorPage

@allure.feature("Калькулятор")
class TestCalculator:

    def setup_method(self):
        chromedriver_autoinstaller.install()
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
        self.calculator_page = CalculatorPage(self.driver)

    @allure.title("Сложение чисел 7 и 8 в калькуляторе")
    @allure.description("Проверка корректности сложения чисел с задержкой")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_calculator_addition(self):
        """Тест сложения чисел в калькуляторе с задержкой."""
        with allure.step("Установка задержки 45 секунд"):
            self.calculator_page.set_delay("45")

        with allure.step("Ввод чисел и операции: 7 + 8"):
            self.calculator_page.click_button_7()
            self.calculator_page.click_button_plus()
            self.calculator_page.click_button_8()
            self.calculator_page.click_equals()

        @allure.step("Проверка результата вычисления")
        def check_result():
            result = self.calculator_page.get_result()
            assert result == "15", f"Ожидаемый результат '15', но получен '{result}'"
        check_result()

    def teardown_method(self):
        if self.driver:
            self.driver.quit()
