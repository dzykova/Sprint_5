import pytest
import uuid
import random
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def email():
    return f"test_{uuid.uuid4().hex}@gmail.com"

@pytest.fixture
def incorrect_email():
    return f"test_{uuid.uuid4().hex}"

@pytest.fixture
def book_name():
    return f"Любовь во времена холеры {random.randint(100, 999)}"
