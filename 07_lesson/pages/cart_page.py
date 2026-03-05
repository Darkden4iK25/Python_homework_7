from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class CartPage:
    """Класс Page Object для страницы корзины интернет‑магазина."""

    def __init__(self, driver):
        """
        Инициализация страницы корзины.

        Args:
            driver: экземпляр WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_checkout(self):
        """Нажимает кнопку «Checkout» для перехода к оформлению заказа."""
        checkout_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, 'checkout'))
        )
        checkout_button.click()

    def click_continue_shopping(self):
        """Нажимает кнопку «Continue Shopping» для возврата к покупкам."""
        continue_button = self.driver.find_element(By.ID, 'continue-shopping')
        continue_button.click()

    def get_cart_items_count(self):
        """
        Получает количество товаров в корзине.

        Returns:
            int: количество товаров в корзине
        """
        items = self.driver.find_elements(By.CLASS_NAME, 'cart_item')
        return len(items)

    def get_cart_items(self):
        """
        Получает список всех товаров в корзине с их данными.

        Returns:
            list: список словарей с информацией о товарах
                (название, описание, цена, количество)
        """
        cart_items = []
        item_elements = self.driver.find_elements(By.CLASS_NAME, 'cart_item')

        for item in item_elements:
            name = item.find_element(By.CLASS_NAME, 'inventory_item_name').text
            description = item.find_element(By.CLASS_NAME, 'inventory_item_desc').text
            price = item.find_element(By.CLASS_NAME, 'inventory_item_price').text

            cart_items.append({
                'name': name,
                'description': description,
                'price': price
            })

        return cart_items

    def is_item_in_cart(self, product_name):
        """
        Проверяет наличие конкретного товара в корзине.

        Args:
            product_name (str): название товара для проверки

        Returns:
            bool: True, если товар найден в корзине, иначе False
        """
        try:
            self.wait.until(
                EC.presence_of_element_located((
                    By.XPATH, f"//div[@class='inventory_item_name' and text()='{product_name}']"
        ))
            return True
        except:
            return False

    def remove_item_from_cart(self, product_name):
        """
        Удаляет указанный товар из корзины.

        Args:
            product_name (str): название товара для удаления
        """
        remove_button = self.driver.find_element(
            By.XPATH,
            f"//div[text()='{product_name}']/following::button[text()='REMOVE']"
        )
        remove_button.click()

    def get_item_price(self, product_name):
        """
        Получает цену конкретного товара в корзине.

        Args:
            product_name (str): название товара

        Returns:
            str: цена товара в виде строки
        """
        price_element = self.driver.find_element(
            By.XPATH,
            f"//div[text()='{product_name}']/following::div[@class='inventory_item_price']"
        )
        return price_element.text

    def clear_all_items(self):
        """Удаляет все товары из корзины."""
        remove_buttons = self.driver.find_elements(By.XPATH, "//button[text()='REMOVE']")
        for button in remove_buttons:
            button.click()

    def get_subtotal(self):
        """
        Получает промежуточную сумму товаров в корзине (до налогов).

        Returns:
            float: промежуточная сумма
        """
        subtotal_element = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, 'summary_subtotal_label'))
        )
        subtotal_text = subtotal_element.text
        # Извлекаем числовое значение из строки вида «Item total: $58.29»
        subtotal_value = float(subtotal_text.replace('Item total: $', ''))
        return subtotal_value
