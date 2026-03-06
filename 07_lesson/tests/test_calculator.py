import pytest
from selenium import webdriver
from calculator_page import CalculatorPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_calculator(driver):
    calculator_page = CalculatorPage(driver)
    calculator_page.open()
    calculator_page.set_delay("45")
    calculator_page.click_seven()
    calculator_page.click_plus()
    calculator_page.click_eight()
    calculator_page.click_equals()
    result = calculator_page.get_result(45)
    assert result == "15"