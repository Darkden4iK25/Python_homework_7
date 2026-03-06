import pytest
from selenium import webdriver
from login_page import LoginPage
from main_page import MainPage
from cart_page import CartPage
from checkout_page import CheckoutPage

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

def test_shop(driver):
    # Создаём объекты страниц
    login_page = LoginPage(driver)
    main_page = MainPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    # Шаг 1: открываем сайт магазина и авторизуемся
    login_page.open()
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    # Шаг 2: добавляем товары в корзину
    main_page.add_backpack_to_cart()
    main_page.add_bolt_tshirt_to_cart()
    main_page.add_onesie_to_cart()

    # Шаг 3: переходим в корзину
    main_page.go_to_cart()

    # Шаг 4: нажимаем кнопку Checkout
    cart_page.click_checkout()

    # Шаг 5: заполняем форму данными
    checkout_page.enter_first_name("John")
    checkout_page.enter_last_name("Doe")
    checkout_page.enter_postal_code("12345")
    checkout_page.click_continue()

    # Шаг 6: получаем итоговую стоимость
    total_price_text = checkout_page.get_total_price()

    # Шаг 7: проверяем, что итоговая сумма равна $58.29
    expected_total = "$58.29"
    assert total_price_text == expected_total, f"Ожидаемая итоговая стоимость: {expected_total}, но получено: {total_price_text}"
