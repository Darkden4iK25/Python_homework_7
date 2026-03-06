from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    def open(self):
        self.driver.get("https://www.saucedemo.com/")

    def enter_username(self, username):
        username_element = self.driver.find_element(*self.username_input)
        username_element.send_keys(username)

    def enter_password(self, password):
        password_element = self.driver.find_element(*self.password_input)
        password_element.send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()