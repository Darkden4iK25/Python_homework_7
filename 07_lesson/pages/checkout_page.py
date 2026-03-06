from selenium.webdriver.common.by import By

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.first_name_input = (By.ID, "first-name")
        self.last_name_input = (By.ID, "last-name")
        self.postal_code_input = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.total_price = (By.CLASS_NAME, "summary_total_label")

    def enter_first_name(self, first_name):
        first_name_element = self.driver.find_element(*self.first_name_input)
        first_name_element.send_keys(first_name)

    def enter_last_name(self, last_name):
        last_name_element = self.driver.find_element(*self.last_name_input)
        last_name_element.send_keys(last_name)

    def enter_postal_code(self, postal_code):
        postal_code_element = self.driver.find_element(*self.postal_code_input)
        postal_code_element.send_keys(postal_code)

    def click_continue(self):
        self.driver.find_element(*self.continue_button).click()

    def get_total_price(self):
        total_element = self.driver.find_element(*self.total_price)
        return total_element.text