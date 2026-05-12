from selenium.webdriver.common.by import By
from .base_page import BasePage

class CheckoutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
        self.FIRST_NAME = (By.ID, "first-name")
        self.LAST_NAME = (By.ID, "last-name")
        self.ZIP_CODE = (By.ID, "postal-code")
        self.CONTINUE_BTN = (By.ID, "continue")
        
        self.TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
        self.FINISH_BTN = (By.ID, "finish")
        
        self.COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_customer_info(self, first_name, last_name, zip_code):
        """Remplit le formulaire de livraison et continue."""
        self.send_keys(self.FIRST_NAME, first_name)
        self.send_keys(self.LAST_NAME, last_name)
        self.send_keys(self.ZIP_CODE, zip_code)
        self.click(self.CONTINUE_BTN)

    def get_total_price(self):
        """Récupère le prix total affiché (ex: 'Total: $32.39')."""
        return self.get_text(self.TOTAL_LABEL)

    def finish_order(self):
        """Clique sur le bouton final pour valider la commande."""
        self.click(self.FINISH_BTN)

    def get_confirmation_message(self):
        """Récupère le message de succès final."""
        return self.get_text(self.COMPLETE_HEADER)