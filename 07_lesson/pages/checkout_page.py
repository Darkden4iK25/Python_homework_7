from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class CheckoutPage:
    """Класс Page Object для страницы оформления заказа в интернет‑магазине."""

    def __init__(self, driver):
        """
        Инициализация страницы оформления заказа.

        Args:
            driver: экземпляр WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_checkout_form(self, first_name, last_name, zip_code):
        """
        Заполняет форму оформления заказа персональными данными.

        Args:
            first_name (str): имя покупателя
            last_name (str): фамилия покупателя
            zip_code (str): почтовый индекс
        """
        # Заполняем поле «Имя»
        first_name_field = self.wait.until(
            EC.presence_of_element_located((By.ID, 'first-name'))
        )
        first_name_field.clear()
        first_name_field.send_keys(first_name)

        # Заполняем поле «Фамилия»
        last_name_field = self.driver.find_element(By.ID, 'last-name')
        last_name_field.clear()
        last_name_field.send_keys(last_name)

        # Заполняем поле «Почтовый индекс»
        zip_code_field = self.driver.find_element(By.ID, 'postal-code')
        zip_code_field.clear()
        zip_code_field.send_keys(zip_code)

    def click_continue(self):
        """Нажимает кнопку «Continue» для перехода к подтверждению заказа."""
        continue_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, 'continue'))
        )
        continue_button.click()

    def click_cancel(self):
        """Нажимает кнопку «Cancel» для отмены оформления заказа."""
        cancel_button = self.driver.find_element(By.ID, 'cancel')
        cancel_button.click()

    def get_total_price(self):
        """
        Получает итоговую стоимость заказа.

        Returns:
            float: итоговая сумма заказа
        """
        total_element = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, 'summary_total_label'))
        )
        total_text = total_element.text
        # Извлекаем числовое значение из строки вида «Total: $58.29»
        total_value = float(total_text.replace('Total: $', ''))
        return total_value

    def get_item_total(self):
        """
        Получает промежуточную сумму (до налогов).

        Returns:
            float: сумма товаров без учёта налогов
        """
        item_total_element = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, 'summary_subtotal_label'))
        )
        item_total_text = item_total_element.text
        # Извлекаем числовое значение из строки вида «Item total: $58.29»
        item_total_value = float(item_total_text.replace('Item total: $', ''))
        return item_total_value

    def get_tax_amount(self):
        """
        Получает сумму налога.

        Returns:
            float: сумма налога
        """
        tax_element = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, 'summary_tax_label'))
        )
        tax_text = tax_element.text
        # Извлекаем числовое значение из строки вида «Tax: $4.80»
        tax_value = float(tax_text.replace('Tax: $', ''))
        return tax_value

    def get_error_message(self):
        """
        Получает сообщение об ошибке валидации формы.

        Returns:
            str: текст сообщения об ошибке
        """
        error_element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, '//h3[@data-test="error"]'))
        )
        return error_element.text

    def is_error_displayed(self):
        """
        Проверяет, отображается ли сообщение об ошибке.

        Returns:
            bool: True, если ошибка видна, иначе False
        """
        try:
            self.wait.until(
                EC.visibility_of_element_located((By.XPATH, '//h3[@data-test="error"]'))
            )
            return True
        except:
            return False

    def clear_form_fields(self):
        """Очищает все поля формы оформления заказа."""
        fields = ['first-name', 'last-name', 'postal-code']
        for field_id in fields:
            field = self.driver.find_element(By.ID, field_id)
            field.clear()
