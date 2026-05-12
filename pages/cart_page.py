from selenium.webdriver.common.by import By
from .base_page import BasePage

class CartPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
        self.CHECKOUT_BTN = (By.ID, "checkout")
        
        self.ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
        
        self.CONTINUE_SHOPPING_BTN = (By.ID, "continue-shopping")

    def start_checkout(self):
        """Utilise la méthode click de BasePage pour garantir l'attente du bouton."""
        # self.click utilise en interne WebDriverWait + expected_conditions
        self.click(self.CHECKOUT_BTN)
        
    def get_first_item_name(self):
        """Récupère le nom du premier produit présent dans le panier."""
        return self.get_text(self.ITEM_NAME)