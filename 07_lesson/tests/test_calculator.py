import unittest
from config.test_config import CALCULATOR_URL, DEFAULT_DELAY, EXPECTED_RESULT
from pages.calculator_page import CalculatorPage
from utils.driver_factory import DriverFactory

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.driver = DriverFactory.get_driver('chrome')
        self.driver.get(CALCULATOR_URL)
        self.page = CalculatorPage(self.driver)

    def test_calculator_addition(self):
        self.page.set_delay(DEFAULT_DELAY)
        self.page.click_button('7')
        self.page.click_button('+')
        self.page.click_button('8')
        self.page.click_button('=')
        result = self.page.get_result()
        self.assertEqual(result, EXPECTED_RESULT)

    def tearDown(self):
        self.driver.quit()