import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.logger_config import setup_logger

logger = setup_logger()
driver = webdriver.Chrome()
driver.maximize_window()

def take_screenshot(name):
    """Utilitaire pour enregistrer une capture d'écran"""
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    path = f"screenshots/{name}_{int(time.time())}.png"
    driver.save_screenshot(path)
    logger.info(f"Capture d'écran enregistrée : {path}")

def run_tests():
    login_pg = LoginPage(driver)
    inv_pg = InventoryPage(driver)
    cart_pg = CartPage(driver)
    check_pg = CheckoutPage(driver)

    try:
        logger.info("Début Scénario 1 : Connexion réussie")
        login_pg.load()
        login_pg.login("standard_user", "secret_sauce")
        assert "inventory" in driver.current_url
        logger.info("Utilisateur connecté avec succès.")

        logger.info("Début Scénario 3 : Ajout produit")
        inv_pg.add_backpack_to_cart()
        assert inv_pg.get_text(inv_pg.CART_BADGE) == "1"
        take_screenshot("produit_ajoute_panier")
        logger.info("Produit ajouté au panier et badge vérifié.")

        logger.info("Début Scénario 4 : Parcours d'achat complet")
        inv_pg.go_to_cart()

        assert cart_pg.get_text(cart_pg.ITEM_NAME) == "Sauce Labs Backpack"
        logger.info("Produit vérifié dans le panier.")

        cart_pg.start_checkout() 
        logger.info("Passage au checkout...")
        check_pg.fill_customer_info("John", "Doe", "59000")
        
        total_text = check_pg.get_total_price()
        assert "32.39" in total_text
        logger.info(f"Prix total vérifié : {total_text}")
        
        check_pg.finish_order()
        assert check_pg.get_confirmation_message() == "Thank you for your order!"
        take_screenshot("confirmation_achat_finale")
        logger.info("Scénario 4 terminé avec succès.")

        driver.get("https://www.saucedemo.com/inventory.html")
        logger.info("Début Scénario 5 : Déconnexion")
        inv_pg.logout()
        assert login_pg.wait_for_element(login_pg.LOGIN_BTN)
        logger.info("Déconnexion réussie.")

        logger.info("Début Scénario 2 : Connexion refusée")
        login_pg.login("locked_out_user", "secret_sauce")
        error_msg = login_pg.get_text(login_pg.ERROR_MSG)
        assert "locked out" in error_msg.lower()
        logger.info(f"Accès refusé vérifié : {error_msg}")

        print("\n TOUS LES TESTS ONT RÉUSSI !")

    except Exception as e:
        logger.error(f"Échec durant les tests : {e}")
        take_screenshot("erreur_critique")
        print(f"\n ERREUR : {e}")
    
    finally:
        logger.info("Fermeture du navigateur.")
        driver.quit()

if __name__ == "__main__":
    run_tests()