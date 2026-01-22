from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    URL = "https://parabank.parasoft.com/parabank/index.htm"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        self.wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(username)
        self.driver.find_element(By.NAME, "password").send_keys(password)
        self.driver.find_element(By.XPATH, "//input[@value='Log In']").click()

    def get_error_message(self):
        return self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "error"))
        ).text

    def click_forgot_password(self):
        self.driver.find_element(By.LINK_TEXT, "Forgot login info?").click()
