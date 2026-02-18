from pages.login_page import LoginPage


def test_valid_login(driver):
    login = LoginPage(driver)

    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    assert "inventory" in driver.current_url


def test_invalid_login(driver):
    login = LoginPage(driver)

    login.enter_username("standard_user")
    login.enter_password("wrong_password")
    login.click_login()

    assert "Epic sadface" in login.get_error_message()

def test_empty_username(driver):
    login = LoginPage(driver)
    login.enter_username("")
    login.enter_password("secret_sauce")
    login.click_login()

    assert "Username is required" in login.get_error_message()

def test_empty_password(driver):
    login = LoginPage(driver)
    login.enter_username("standard_user")
    login.enter_password("")
    login.click_login()

    assert "Password is required" in login.get_error_message()


