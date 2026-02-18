from selenium.webdriver.common.by import By


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    # Add single product
    def add_backpack(self):
        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Remove single product
    def remove_backpack(self):
        self.driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

    # Add multiple products
    def add_bike_light(self):
        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()

    # Click cart icon
    def click_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Get cart badge number
    def get_cart_badge(self):
        return self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text

