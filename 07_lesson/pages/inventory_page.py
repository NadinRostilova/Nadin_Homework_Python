from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_product_to_cart(self, product_name):
        # Локаторы для кнопок "Add to Cart" по названию товара
        locator = (By.XPATH, f"//div[text()='{product_name}']/following::button[text()='Add to cart']")
        add_button = self.wait.until(EC.element_to_be_clickable(locator))
        add_button.click()

    def go_to_cart(self):
        cart_link = self.wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
        )
        cart_link.click()
