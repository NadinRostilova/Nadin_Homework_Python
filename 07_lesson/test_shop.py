import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService

@pytest.fixture
def driver():
    # Указываем ПОЛНЫЙ путь к вашему geckodriver.exe
    geckodriver_path = r"C:\Users\nadin\Downloads\geckodriver-v0.36.0-win64\geckodriver.exe"

 
    service = FirefoxService(executable_path=geckodriver_path)
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_shop_checkout(driver):
    # 1. Открываем сайт и авторизуемся
    login_page = LoginPage(driver)
    login_page.open()
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    # 2. Добавляем товары в корзину
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
    inventory_page.add_product_to_cart("Sauce Labs Onesie")

    # 3. Переходим в корзину и нажимаем Checkout
    inventory_page.go_to_cart()
    cart_page = CartPage(driver)
    cart_page.click_checkout()

    # 4. Заполняем форму
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_personal_info(
        first_name="Иван",
        last_name="Иванов",
        zip_code="12345"
    )

    # 5. НАЖИМАЕМ КНОПКУ "Continue" (критично!)
    checkout_page.click_continue()  # ← ЭТОТ ШАГ БЫЛ ПРОПУЩЕН!

    # 6. Проверяем итоговую сумму
    total = checkout_page.get_total_price()
    assert total == "58.29", f"Ожидаемая сумма $58.29, но получено ${total}"