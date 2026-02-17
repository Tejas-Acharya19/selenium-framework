from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

class DashboardPage:
    def __init__(self, driver):

    def go_to_pim(self):
        pim_menu = self.driver.find_element(By.XPATH, "//span[text()='PIM']")
        self.driver = driver
        ActionChains(self.driver).move_to_element(pim_menu).click().perform()

    def logout(self):
        self.driver.find_element(By.XPATH, "//span[@class='oxd-userdropdown-tab']").click()
        self.driver.find_element(By.XPATH, "//a[text()='Logout']").click()
