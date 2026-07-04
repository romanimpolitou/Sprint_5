from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators

def test_registration_success_creates_account(new_user):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*Locators.account_button).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.register_button))
    driver.find_element(*Locators.register_button).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.register_submit_button))
    driver.find_element(*Locators.register_name).send_keys(new_user["username"])
    driver.find_element(*Locators.register_email).send_keys(new_user["email"])
    driver.find_element(*Locators.register_password).send_keys(new_user["password"])
    driver.find_element(*Locators.register_submit_button).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_header))
    assert driver.find_element(*Locators.login_header).text == 'Вход'
    driver.quit()

def test_registration_fails_with_invalid_password_less_than_6_chars(new_user):
    new_user["password"] = "qwert"
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*Locators.account_button).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.register_button))
    driver.find_element(*Locators.register_button).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.register_submit_button))
    driver.find_element(*Locators.register_name).send_keys(new_user["username"])
    driver.find_element(*Locators.register_email).send_keys(new_user["email"])
    driver.find_element(*Locators.register_password).send_keys(new_user["password"])
    driver.find_element(*Locators.register_submit_button).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.incorrect_password_notification))
    assert driver.find_element(*Locators.incorrect_password_notification).text == 'Некорректный пароль'
    driver.quit()