import unittest
from config.test_config import SHOP_URL, USERNAME, PASSWORD, EXPECTED_TOTAL, PRODUCTS_TO_ADD, CHECKOUT_DATA
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.driver_factory import DriverFactory



class TestShop(unittest.TestCase):
    """Тест-класс для проверки функциональности интернет‑магазина."""

    def setUp(self):
        """Настройка окружения перед каждым тестом."""
        self.driver = DriverFactory.get_driver('firefox')
        self.driver.get(SHOP_URL)

        # Инициализация страниц
        self.login_page = LoginPage(self.driver)
        self.inventory_page = InventoryPage(self.driver)
        self.cart_page = CartPage(self.driver)
        self.checkout_page = CheckoutPage(self.driver)

    def test_shop_checkout_process(self):
        """
        Тест полного процесса оформления заказа:
        1. Авторизация
        2. Добавление товаров в корзину
        3. Переход в корзину и оформление заказа
        4. Заполнение данных
        5. Проверка итоговой суммы
        """
        # Шаг 1: Авторизация
        self.login_page.enter_username(USERNAME)
        self.login_page.enter_password(PASSWORD)
        self.login_page.click_login()

        # Шаг 2: Добавление товаров в корзину
        for product_name in PRODUCTS_TO_ADD:
            self.inventory_page.add_product_to_cart(product_name)

        # Шаг 3: Переход в корзину и начало оформления заказа
        self.inventory_page.go_to_cart()
        self.cart_page.click_checkout()

        # Шаг 4: Заполнение формы данных для оформления заказа
        self.checkout_page.fill_checkout_form(
            CHECKOUT_DATA['first_name'],
            CHECKOUT_DATA['last_name'],
            CHECKOUT_DATA['zip_code']
        )
        self.checkout_page.click_continue()

        # Шаг 5: Проверка итоговой стоимости
        total_price = self.checkout_page.get_total_price()
        self.assertAlmostEqual(
            total_price,
            EXPECTED_TOTAL,
            places=2,
            msg=f'Ожидаемая сумма: ${EXPECTED_TOTAL}, фактическая: ${total_price}'
        )

    def tearDown(self):
        """Очистка окружения после каждого теста."""
        if self.driver:
            self.driver.quit()


if __name__ == '__main__':
    unittest.main()
