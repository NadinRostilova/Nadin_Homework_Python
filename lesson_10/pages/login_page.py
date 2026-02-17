import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    """Страница авторизации (Login)."""

    def __init__(self, driver):
        """
        Инициализация страницы авторизации.

        Args:
            driver (webdriver): Экземпляр драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открытие страницы авторизации")
    def open(self) -> None:
        """
        Открывает страницу авторизации.

        Returns:
            None
        """
        self.driver.get("https://www.saucedemo.com/")

    @allure.step("Ввод имени пользователя: {username}")
    def enter_username(self, username: str) -> None:
        """
        Вводит имя пользователя в поле логина.

        Args:
            username (str): Логин/имя пользователя.

        Returns:
            None
        """
        username_field = self.wait.until(
            EC.presence_of_element_located((By.ID, "user-name"))
        )
        username_field.send_keys(username)

    @allure.step("Ввод пароля")
    def enter_password(self, password: str) -> None:
        """
        Вводит пароль в соответствующее поле.

        Args:
            password (str): Пароль пользователя.

        Returns:
            None
        """
        password_field = self.wait.until(
            EC.presence_of_element_located((By.ID, "password"))
        )
        password_field.send_keys(password)

    @allure.step("Нажатие кнопки входа")
    def click_login(self) -> None:
        """
        Нажимает кнопку входа для авторизации.

        Returns:
            None
        """
        login_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        )
        login_button.click()
