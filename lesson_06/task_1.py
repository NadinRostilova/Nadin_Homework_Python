from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)
try:
    driver.get("http://uitestingplayground.com/ajax")
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.btn-primary'))
    )
    button.click()
    message_element = WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, 'p.bg-success'))
    )
    message_text = message_element.text
    print(f"Сообщение: {message_text}")

except Exception as e:
    print(f"Произошла ошибка: {e}")

finally:
    driver.quit()

