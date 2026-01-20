import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Safari()
    driver.maximize_window()
    yield driver
    driver.quit()
