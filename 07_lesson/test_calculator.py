import pytest
import chromedriver_autoinstaller
from selenium import webdriver
from calculator_page import CalculatorPage

class TestCalculator:
    def setup_method(self):
        chromedriver_autoinstaller.install()
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
        self.calculator_page = CalculatorPage(self.driver)

    def test_calculator_addition(self):
        self.calculator_page.set_delay("45")
        self.calculator_page.click_button_7()
        self.calculator_page.click_button_plus()
        self.calculator_page.click_button_8()
        self.calculator_page.click_equals()
        result = self.calculator_page.get_result()
        assert result == "15", f"Ожидаемый результат '15', но получен '{result}'"

    def teardown_method(self):
        if self.driver:
            self.driver.quit()
