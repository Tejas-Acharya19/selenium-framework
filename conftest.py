import pytest
from selenium import webdriver
from utils import config

@pytest.fixture(scope="class")
def setup(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(config.BASE_URL)
    request.cls.driver = driver
    yield
    driver.quit()

# import pytest
# from selenium import webdriver
#from selenium.webdriver.chrome.service import Service
#from webdriver_manager.chrome import ChromeDriverManager

# @pytest.fixture()
# def setup():
#     service = Service(ChromeDriverManager().install())
#     driver = webdriver.Chrome(service=service)
#     driver.maximize_window()
#     driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
#     yield driver
#     driver.quit()
#
