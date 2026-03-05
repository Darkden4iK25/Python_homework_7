from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class InventoryPage:
    """Класс Page Object для главной страницы интернет‑магазина."""

    def __init__(self, driver):
        """
        Инициализация страницы инвентаря.

        Args:
            driver: экземпляр WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_product_to_cart(self, product_name):
        """
        Добавляет указанный товар в корзину.

        Args:
            product_name (str): название товара для добавления
        """
        # Ожидаем видимости товара и находим кнопку «Add to Cart»
        add_to_cart_button = self.wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                f"//div[@class='inventory_item' and .//div[text()='{product_name}']]"
                f"/div[@class='pricebar']/button"
            ))
        )
        add_to_cart_button.click()

    def go_to_cart(self):
        """Переходит в корзину, нажимая на иконку корзины."""
        cart_link = self.wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, 'shopping_cart_link'))
        )
        cart_link.click()

    def is_product_in_inventory(self, product_name):
        """
        Проверяет наличие товара на странице инвентаря.

        Args:
            product_name (str): название товара для проверки

        Returns:
            bool: True, если товар найден, иначе False
        """
        try:
            self.wait.until(
                EC.presence_of_element_located((
                    By.XPATH, f"//div[text()='{product_name}']"
        ))
            return True
        except:
            return False

    def get_product_price(self, product_name):
        """
        Получает цену указанного товара.

        Args:
            product_name (str): название товара

        Returns:
            str: цена товара в виде строки
        """
        price_element = self.driver.find_element(
            By.XPATH,
            f"//div[@class='inventory_item' and .//div[text()='{product_name}']]//div[@class='pricebar']/div[@class='inventory_item_price']"
        )
        return price_element.text

    def get_all_products(self):
        """
        Получает список всех доступных товаров на странице.

        Returns:
            list: список названий товаров
        """
        products = self.driver.find_elements(By.CLASS_NAME, 'inventory_item_name')
        return [product.text for product in products]

    def sort_products_by(self, sort_option):
        """
        Сортирует товары по указанному параметру.

        Args:
            sort_option (str): параметр сортировки
                'name_az' — по имени (A‑Z)
                'name_za' — по имени (Z‑A)
                'price_lohi' — по цене (низкая → высокая)
                'price_hilo' — по цене (высокая → низкая)
        """
        sort_dropdown = self.driver.find_element(By.CLASS_NAME, 'product_sort_container')
        sort_dropdown.click()

        sort_option_element = self.driver.find_element(
            By.XPATH, f"//option[@value='{sort_option}']"
        )
        sort_option_element.click()
