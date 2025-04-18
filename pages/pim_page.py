from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PIMPage:
    def __init__(self, driver):
        self.driver = driver

    def click_add_employee(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.LINK_TEXT, "Add Employee"))).click()

    def add_employee(self, first, middle, last):
        self.driver.find_element(By.NAME, "firstName").send_keys(first)
        self.driver.find_element(By.NAME, "middleName").send_keys(middle)
        self.driver.find_element(By.NAME, "lastName").send_keys(last)
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

    def go_to_employee_list(self):
        self.driver.find_element(By.LINK_TEXT, "Employee List").click()

    def verify_employee(self, name):
        rows = self.driver.find_elements(By.XPATH, "//div[@class='oxd-table-card']")
        for row in rows:
            if name in row.text:
                print(f"Name Verified: {name}")
                return True
        return False
