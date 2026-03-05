from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

class DriverFactory:
    @staticmethod
    def get_driver(browser_name='chrome'):
        if browser_name.lower() == 'chrome':
            options = ChromeOptions()
            options.add_argument('--start-maximized')
            return webdriver.Chrome(options=options)
        elif browser_name.lower() == 'firefox':
            options = FirefoxOptions()
            options.add_argument('--start-maximized')
            return webdriver.Firefox(options=options)
        else:
            raise ValueError(f"Unsupported browser: {browser_name}")