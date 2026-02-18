from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_complete_checkout_with_valid_details(logged_in_driver):

    inventory = InventoryPage(logged_in_driver)
    checkout = CheckoutPage(logged_in_driver)

    # Add product
    inventory.add_backpack()

    # Go to cart
    checkout.click_cart()

    # Start checkout
    checkout.click_checkout()

    # Enter details
    checkout.enter_first_name("Anu")
    checkout.enter_last_name("Naik")
    checkout.enter_postal_code("560001")

    checkout.click_continue()
    checkout.click_finish()

    assert "Thank you" in checkout.get_success_message()

def test_checkout_mandatory_fields_missing(logged_in_driver):

    inventory = InventoryPage(logged_in_driver)
    checkout = CheckoutPage(logged_in_driver)

    inventory.add_backpack()
    checkout.click_cart()
    checkout.click_checkout()

    # Leave fields empty
    checkout.enter_first_name("")
    checkout.enter_last_name("")
    checkout.enter_postal_code("")

    checkout.click_continue()

    assert "Error" in checkout.get_error_message()
