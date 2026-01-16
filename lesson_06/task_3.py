from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")
    print("Страница загружена")
    # Ждем появления картинки с id="award"
    award_img = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.ID, "award"))
    )
    # Ждем полной загрузки картинки, проверяя атрибут complete
    WebDriverWait(driver, 20).until(
        lambda driver: award_img.get_attribute("complete") in ["true", True]
    )
    src_value = award_img.get_attribute("src")
    print(f'Значение атрибута src у картинки с id="award": {src_value}')
except Exception as e:
    print(f"Произошла ошибка: {e}")
finally:
    driver.quit()
