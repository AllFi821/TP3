from selenium.webdriver.common.by import By
from .base_page import BasePage

# Dans pages/login_page.py

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.saucedemo.com/"
        self.USER_INPUT = (By.ID, "user-name")
        self.PWD_INPUT = (By.ID, "password")
        self.LOGIN_BTN = (By.ID, "login-button")
        
        self.ERROR_MSG = (By.CSS_SELECTOR, "h3[data-test='error']")

    def load(self):
        """Charge la page de connexion dans le navigateur."""
        self.driver.get(self.url)

    def login(self, username, password):
        """
        Effectue une tentative de connexion.
        Utilise les méthodes héritées de BasePage pour plus de stabilité.
        """
        self.send_keys(self.USER_INPUT, username)
        self.send_keys(self.PWD_INPUT, password)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        """Récupère le texte du message d'erreur en cas d'échec de connexion."""
        return self.get_text(self.ERROR_MSG)