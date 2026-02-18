import pytest
from selenium import webdriver

@pytest.fixture

def setup():
    driver=webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver



@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


