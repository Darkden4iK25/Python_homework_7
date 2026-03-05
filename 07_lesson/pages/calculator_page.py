from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)

    def set_delay(self, delay_value):
        delay_input = self.wait.until(
            EC.presence_of_element_located((By.ID, 'delay'))
        )
        delay_input.clear()
        delay_input.send_keys(str(delay_value))

    def click_button(self, button_text):
        button = self.driver.find_element(
            By.XPATH, f"//span[text()='{button_text}']"
        )
        button.click()

    def get_result(self):
        result_field = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, '.screen'))
        )
        return result_field.text
