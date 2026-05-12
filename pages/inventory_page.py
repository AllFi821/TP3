from selenium.webdriver.common.by import By
from .base_page import BasePage
import logging

class InventoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.logger = logging.getLogger(__name__)
        
        self.TITLE = (By.CLASS_NAME, "title")
        self.CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
        self.ADD_BACKPACK_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.MENU_BTN = (By.ID, "react-burger-menu-btn")
        self.LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def add_backpack_to_cart(self):
        self.click(self.ADD_BACKPACK_BTN)

    def go_to_cart(self):
        self.click((By.CLASS_NAME, "shopping_cart_link"))

    def logout(self):
        self.logger.info("Ouverture du menu latéral")
        
        menu_btn = self.driver.find_element(*self.MENU_BTN)
        
        self.driver.execute_script("arguments[0].click();", menu_btn)
        
        self.wait_for_clickable(self.LOGOUT_LINK)
        
        self.logger.info("Clic sur le bouton de déconnexion")
        self.click(self.LOGOUT_LINK)