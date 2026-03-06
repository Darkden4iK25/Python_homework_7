from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.delay_input = (By.ID, "delay")
        self.button_7 = (By.XPATH, "//span[text()='7']")
        self.button_8 = (By.XPATH, "//span[text()='8']")
        self.button_plus = (By.XPATH, "//span[text()='+']")
        self.button_equals = (By.XPATH, "//span[text()=\"=\"]")
        self.result_field = (By.CSS_SELECTOR, ".screen")

    def open(self):
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    def set_delay(self, delay):
        delay_element = self.driver.find_element(*self.delay_input)
        delay_element.clear()
        delay_element.send_keys(delay)

    def click_seven(self):
        self.driver.find_element(*self.button_7).click()

    def click_eight(self):
        self.driver.find_element(*self.button_8).click()

    def click_plus(self):
        self.driver.find_element(*self.button_plus).click()

    def click_equals(self):
        self.driver.find_element(*self.button_equals).click()

    def get_result(self, timeout):
        wait = WebDriverWait(self.driver, timeout + 5)
        result_element = wait.until(
            EC.text_to_be_present_in_element(self.result_field, "")
        )
        return self.driver.find_element(*self.result_field).text