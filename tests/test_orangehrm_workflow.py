import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from utils.config import USERNAME, PASSWORD

@pytest.mark.usefixtures("setup")
class TestOrangeHRM:

    def test_workflow(self):
        login = LoginPage(self.driver)
        dashboard = DashboardPage(self.driver)
        pim = PIMPage(self.driver)

        # Login
        login.login(USERNAME, PASSWORD)

        # Navigate to PIM
        dashboard.go_to_pim()

        # Add Employees
        employees = [("John", "A", "Doe"), ("Jane", "B", "Smith"), ("Alice", "C", "Johnson")]
        for first, middle, last in employees:
            pim.click_add_employee()
            pim.add_employee(first, middle, last)
            dashboard.go_to_pim()  # navigate back to PIM for next add

        # Verify Employees
        pim.go_to_employee_list()
        for first, _, last in employees:
            assert pim.verify_employee(f"{first} {last}")

        # Logout
        dashboard.logout()
