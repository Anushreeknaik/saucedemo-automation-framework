from pages.inventory_page import InventoryPage


# Add product
def test_add_product_to_cart(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    inventory.add_backpack()

    assert inventory.get_cart_badge() == "1"


# Remove product
def test_remove_product_from_cart(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    inventory.add_backpack()
    inventory.remove_backpack()

    # After removal badge should not exist
    assert "shopping_cart_badge" not in logged_in_driver.page_source


# Multiple products
def test_add_multiple_products(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    inventory.add_backpack()
    inventory.add_bike_light()

    assert inventory.get_cart_badge() == "2"


# Cart badge updates when product added
def test_cart_badge_updates_on_add(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    inventory.add_backpack()

    assert inventory.get_cart_badge() == "1"


# Cart badge updates when product removed
def test_cart_badge_updates_on_remove(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    inventory.add_backpack()
    inventory.remove_backpack()

    assert "shopping_cart_badge" not in logged_in_driver.page_source
