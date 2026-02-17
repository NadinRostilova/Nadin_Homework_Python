from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class InventoryPage:
    """Страница каталога товаров (Inventory)."""

    def __init__(self, driver):
        """
        Инициализация страницы каталога.

        Args:
            driver (webdriver): Экземпляр драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Добавление товара '{product_name}' в корзину")
    def add_product_to_cart(self, product_name):
        """
        Добавляет указанный товар в корзину.

        Args:
            product_name (str): Название товара для добавления.
        """
        try:
            # Локатор для кнопки "Add to Cart" по названию товара
            locator = (
                By.XPATH,
                f"//div[text()='{product_name}']/following::button[text()='Add to cart']"
            )
            add_button = self.wait.until(EC.element_to_be_clickable(locator))
            add_button.click()
            # Прокручиваем кнопку в видимую область
            #self.driver.execute_script(
               # "arguments[0].scrollIntoView({block: 'center'});",
               # add_button
           # )
            
            #add_button.click()

            # Прикрепляем скриншот успешного добавления
            #allure.attach(
              #  self.driver.get_screenshot_as_png(),
               # name=f"added_{product_name}_success",
              #  attachment_type=allure.attachment_type.PNG
            #)

        except Exception as exc:
            # Прикрепляем скриншот ошибки
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name=f"add_{product_name}_failed",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError(
                f"Не удалось добавить товар '{product_name}' в корзину. "
                f"Локатор: {locator}. Ошибка: {str(exc)}"
            ) from exc

    @allure.step("Переход в корзину через иконку корзины")
    def go_to_cart(self):
        """
        Переходит на страницу корзины через иконку корзины в шапке сайта.
        """
        try:
            cart_link = self.wait.until(
                EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
            )
            cart_link.click()

            # Прикрепляем скриншот перехода в корзину
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="cart_navigation_success",
                attachment_type=allure.attachment_type.PNG
            )

        except Exception as exc:
            # Прикрепляем скриншот ошибки
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="cart_navigation_failed",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError(
                "Не удалось перейти в корзину. Элемент 'shopping_cart_link' не найден или не кликаем."
                f"!Ошибка: {str(exc)}"
            ) from exc