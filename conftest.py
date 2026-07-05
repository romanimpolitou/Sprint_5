import pytest
import random
from selenium import webdriver

@pytest.fixture
def new_user():
    email = f"romanimpolitov50{random.randint(100, 999)}@yandex.ru"
    password = "qwerty"
    username = "Roman"
    return {"username": username, "email": email, "password": password}

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()