from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.delay_input = (By.ID, "delay")
        self.button_7 = (By.XPATH, "//span[text()='7']")
        self.button_plus = (By.XPATH, "//span[text()='+']")
        self.button_8 = (By.XPATH, "//span[text()='8']")
        self.button_equals = (By.XPATH, "//span[text()='=']")
        self.result_screen = (By.CSS_SELECTOR, "div.screen")

    def set_delay(self, seconds: str):
        element = self.driver.find_element(*self.delay_input)
        element.clear()
        element.send_keys(seconds)

    def click_button_7(self):
        element = self.driver.find_element(*self.button_7)
        element.click()

    def click_button_plus(self):
        element = self.driver.find_element(*self.button_plus)
        element.click()

    def click_button_8(self):
        element = self.driver.find_element(*self.button_8)
        element.click()

    def click_equals(self):
        element = self.driver.find_element(*self.button_equals)
        element.click()

    def get_result(self) -> str:
        wait = WebDriverWait(self.driver, 50)
        
        # 1. Ждём появления элемента
        element = wait.until(EC.visibility_of_element_located(self.result_screen))
        
        # 2. Ждём, пока текст станет именно "15"
        wait.until(lambda driver: element.text == "15")
        
        return element.text

