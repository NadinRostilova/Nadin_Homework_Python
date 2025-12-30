from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Настройка Chrome WebDriver
driver = webdriver.Chrome()

try:
    # Переход на страницу
    driver.get("http://uitestingplayground.com/dynamicid")
    
    # Ждем, чтобы страница загрузилась
    time.sleep(2)
    
    # Находим синюю кнопку по CSS-классу
    # Предположим, класс: '.btn-primary'
    button = driver.find_element(By.CSS_SELECTOR, ".btn-primary")
    
    # Кликаем по кнопке
    button.click()
    
    # Немного подождать (по желанию)
    time.sleep(1)
    
finally:
    # Закрываем браузер
    driver.quit()