import pytest
from pages.login_page import LoginPage

# -------------------------
# Test Data
# -------------------------
VALID_USER = {"username": "john", "password": "demo"}

INVALID_USERS = [
    {"username": "wrong", "password": "demo"},  # invalid username
    {"username": "john", "password": "wrong"},  # invalid password
]

# -------------------------
# TEST CASE 1: VALID LOGIN
# -------------------------
def test_login_valid(driver):
    login = LoginPage(driver)
    login.load()
    login.login(VALID_USER["username"], VALID_USER["password"])

    # Check if we are redirected to dashboard or homepage
    assert (
        "overview.htm" in driver.current_url.lower()
        or "index.htm" in driver.current_url.lower()
    )

# -------------------------
# TEST CASE 2 & 3: INVALID LOGINS
# -------------------------
@pytest.mark.parametrize("user", INVALID_USERS)
def test_login_invalid(driver, user):
    login = LoginPage(driver)
    login.load()
    login.login(user["username"], user["password"])

    # ParaBank error message contains 'username' or 'password'
    error_msg = login.get_error_message().lower()
    assert "username" in error_msg or "password" in error_msg or "error" in error_msg

# -------------------------
# TEST CASE 4: EMPTY LOGIN
# -------------------------
def test_login_empty_credentials(driver):
    login = LoginPage(driver)
    login.load()
    login.login("", "")

    # ParaBank shows 'Please enter a username and password.'
    error_msg = login.get_error_message().lower()
    assert "please enter a username" in error_msg
