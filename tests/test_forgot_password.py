from pages.login_page import LoginPage

def test_forgot_password(driver):
    login = LoginPage(driver)
    login.load()
    login.click_forgot_password()

    assert "lookup" in driver.current_url
