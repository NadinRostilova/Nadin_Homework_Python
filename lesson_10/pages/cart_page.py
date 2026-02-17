import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    """Страница корзины интернет‑магазина."""

    def __init__(self, driver):
        """
        Инициализация страницы корзины.

        Args:
            driver (webdriver): Экземпляр драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Переход к оформлению заказа (кнопка Checkout)")
    def click_checkout(self) -> None:
        """
        Нажимает кнопку 'Checkout' для перехода к оформлению заказа.

        Returns:
            None
        """
        checkout_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        )
        checkout_button.click()

