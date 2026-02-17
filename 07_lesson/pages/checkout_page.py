from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        # Увеличиваем время ожидания до 30 секунд
        self.wait = WebDriverWait(driver, 30)

    def fill_personal_info(self, first_name, last_name, zip_code):
        # Заполняем поле "First Name"
        first_name_input = self.wait.until(
            EC.element_to_be_clickable((By.ID, "first-name"))
        )
        first_name_input.clear()
        first_name_input.send_keys(first_name)

        # Заполняем поле "Last Name"
        last_name_input = self.wait.until(
            EC.element_to_be_clickable((By.ID, "last-name"))
        )
        last_name_input.clear()
        last_name_input.send_keys(last_name)

        # Заполняем поле "ZIP/Postal Code"
        zip_input = self.wait.until(
            EC.element_to_be_clickable((By.ID, "postal-code"))
        )
        zip_input.clear()
        zip_input.send_keys(zip_code)

    def click_continue(self):
        """Нажимаем кнопку 'Continue' после заполнения данных"""
        continue_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "continue"))
        )
        continue_button.click()

   
    def get_total_price(self):
    
        total_element = self.wait.until(
            EC.presence_of_element_located((
                By.CLASS_NAME, 
                "summary_total_label"
            ))
        )
        
        total_text = total_element.text.strip()
        print(f"Полный текст элемента: {total_text}")
        
        # Извлекаем сумму после символа $
        if "$" in total_text:
            total_amount = total_text.split("$")[-1].strip()
        else:
            # Если символ $ отсутствует, используем весь текст
            total_amount = total_text
        
        print(f"Итоговая сумма найдена: {total_amount}")
        return total_amount
        
    #except Exception as e:
        #print(f"Ошибка при поиске элемента: {e}")
        #raise
