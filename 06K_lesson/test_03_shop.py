import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_order_total():
    driver = webdriver.Firefox()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    try:
        driver.get("https://www.saucedemo.com/")

        username_input = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
        password_input = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "login-button")
        username_input.send_keys("standard_user")
        password_input.send_keys("secret_sauce")
        login_button.click()

        items_to_add = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie"
        ]

        for item_name in items_to_add:
            item_xpath = f"//div[text()='{item_name}']/ancestor::div[@class='inventory_item']//button"
            add_button = wait.until(EC.element_to_be_clickable((By.XPATH, item_xpath)))
            add_button.click()

        cart_icon = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
        cart_icon.click()

        checkout_button = wait.until(EC.element_to_be_clickable((By.ID, "checkout")))
        checkout_button.click()

        wait.until(EC.presence_of_element_located((By.ID, "first-name"))).send_keys("Ivan")
        driver.find_element(By.ID, "last-name").send_keys("Ivanov")
        driver.find_element(By.ID, "postal-code").send_keys("12345")
        driver.find_element(By.ID, "continue").click()

        total_element = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "summary_total_label")))
        total_text = total_element.text  
        total_amount = total_text.split("$")[-1]
        
        assert total_amount == "58.29", f"Expected total to be $58.29, but got ${total_amount}"

        driver.back()
    finally:
        driver.quit()
