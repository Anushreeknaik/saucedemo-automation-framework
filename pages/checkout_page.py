from selenium.webdriver.common.by import By


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver

    # Click cart
    def click_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Click checkout button
    def click_checkout(self):
        self.driver.find_element(By.ID, "checkout").click()

    # Fill user information
    def enter_first_name(self, firstname):
        self.driver.find_element(By.ID, "first-name").send_keys(firstname)

    def enter_last_name(self, lastname):
        self.driver.find_element(By.ID, "last-name").send_keys(lastname)

    def enter_postal_code(self, postal):
        self.driver.find_element(By.ID, "postal-code").send_keys(postal)

    def click_continue(self):
        self.driver.find_element(By.ID, "continue").click()

    def click_finish(self):
        self.driver.find_element(By.ID, "finish").click()

    # Success message
    def get_success_message(self):
        return self.driver.find_element(By.CLASS_NAME, "complete-header").text

    # Error message
    def get_error_message(self):
        return self.driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
