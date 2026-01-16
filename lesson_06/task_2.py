from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Создаем драйвер Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    # 1. Перейти на сайт
    driver.get("http://uitestingplayground.com/textinput")
    print("Страница загружена")
    # 2. Вводим "SkyPro" в поле с id='newButtonName'
    input_field = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, 'newButtonName'))
    )
    input_field.clear()
    input_field.send_keys("SkyPro")
    # 3. Нажимаем на кнопку с id='updatingButton'
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, 'updatingButton'))
    )
    button.click()
    # 4. После клика ищем обновленную кнопку и получаем её текст
    updated_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, 'updatingButton'))
    )
    button_text = updated_button.text
    print(f'Текущий текст кнопки: "{button_text}"')
    # 5. Выводим "SkyPro"
    print("SkyPro")
except Exception as e:
    print(f"Произошла ошибка: {e}")
finally:
    driver.quit()
