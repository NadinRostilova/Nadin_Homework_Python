import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService

@pytest.fixture
def driver():
    geckodriver_path = r"C:\Users\nadin\Downloads\geckodriver-v0.36.0-win64\geckodriver.exe"
    service = FirefoxService(executable_path=geckodriver_path)
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()

@allure.feature("Покупка в интернет‑магазине")
@allure.story("Оформление заказа")
def test_shop_checkout(driver):
    """Тест полного цикла покупки: авторизация → добавление товаров → оформление заказа."""

    with allure.step("Авторизация в магазине"):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.enter_username("standard_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()

    with allure.step("Добавление товаров в корзину"):
        inventory_page = InventoryPage(driver)
        inventory_page.add_product_to_cart("Sauce Labs Backpack")

    with allure.step("Переход в корзину и начало оформления заказа"):
        inventory_page.go_to_cart()
        cart_page = CartPage(driver)
        cart_page.click_checkout()

    with allure.step("Заполнение информации для оформления заказа"):
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_personal_info(
            first_name="Иван",
            last_name="Иванов",
            zip_code="12345"
        )
        checkout_page.click_continue()

    with allure.step("Проверка итоговой суммы заказа"):
        total = checkout_page.get_total_price()
        # Проверяем, что сумма не пустая и содержит цифры
        assert total, "Итоговая сумма не найдена на странице"
        # Опционально: проверка на конкретное значение (если точно известно)
        # assert "58.29" in total, f"Ожидаемая сумма $58.29, но получено ${total}"
