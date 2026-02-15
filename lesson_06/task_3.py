from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")  
    
    # Ждём появления всех 4 картинок в контейнере
    images = WebDriverWait(driver, 10).until(
        lambda d: d.find_elements(By.CSS_SELECTOR, "#image-container img") and len(d.find_elements(By.CSS_SELECTOR, "#image-container img")) >= 4
    )
    
    # Получаем список картинок
    imgs = driver.find_elements(By.CSS_SELECTOR, "#image-container img")
    
    # Ждем, пока третья картинка полностью загрузится
    third_img = imgs[2]
    WebDriverWait(driver, 10).until(
        lambda d: third_img.get_attribute("complete") == "true" or third_img.get_attribute("complete") is True
    )
    
    # Выводим src третьей картинки
    src_value = third_img.get_attribute("src")
    print(f"Значение src третьей картинки: {src_value}")

except Exception as e:
    print(f"Ошибка: {e}")

finally:
    driver.quit()

