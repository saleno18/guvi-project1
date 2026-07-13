import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

EMAIL = "kirthisivam2504@gmail.com"
PASSWORD = ("KirthiAj@123")

class GuviAutomationTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(10)

    def setUp(self):
        self.driver.get("https://www.guvi.in/")

    def test_01_verify_url(self):
        self.assertEqual(self.driver.current_url, "https://www.guvi.in/")

    def test_02_verify_title(self):
        self.assertEqual(
            self.driver.title,
            "GUVI | Learn to code in your native language"
        )

    def test_03_login_button(self):
        login = self.driver.find_element(By.ID, "login-btn")
        self.assertTrue(login.is_displayed())
        self.assertTrue(login.is_enabled())

    def test_04_signup_button(self):
        signup = self.driver.find_element(By.XPATH, "//button[contains(text(),'Sign Up')]")
        self.assertTrue(signup.is_displayed())

    def test_05_register_page(self):
        self.driver.get("https://www.guvi.in/register/")
        self.assertIn("register", self.driver.current_url)

    def test_06_valid_login_template(self):
        self.driver.find_element(By.ID, "login-btn").click()
        self.driver.find_element(By.ID, "email").send_keys(EMAIL)
        self.driver.find_element(By.ID, "password").send_keys(PASSWORD)
        # self.driver.find_element(By.ID, "login-btn").click()

    def test_07_invalid_login_template(self):
        self.driver.find_element(By.ID, "login-btn").click()
        self.driver.find_element(By.ID, "email").send_keys("kirthi@gmail.com")
        self.driver.find_element(By.ID, "password").send_keys("kirthi@123")
        # self.driver.find_element(By.ID, "login-btn").click()

    def test_08_menu_items(self):
        self.assertTrue(self.driver.find_element(By.XPATH, "//p[text()='Courses']").is_displayed())
        self.assertTrue(self.driver.find_element(By.XPATH, "//p[text()='LIVE Classes']").is_displayed())
        self.assertTrue(self.driver.find_element(By.XPATH, "//p[text()='Practice']").is_displayed())

    def test_09_dobby(self):
        self.assertTrue(self.driver.find_element(By.ID, "zsiq_float").is_displayed())

    def test_10_logout_template(self):
        self.driver.find_element(By.ID, "login-btn").click()
        self.driver.find_element(By.ID, "email").send_keys(EMAIL)
        self.driver.find_element(By.ID, "password").send_keys(PASSWORD)
        # self.driver.find_element(By.ID, "login-btn").click()
        # Add logout locator after inspecting profile menu.

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

if __name__ == "__main__":
    unittest.main()
