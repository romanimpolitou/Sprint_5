from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from data import MY_ACCOUNT

def test_logout_via_logout_button_in_personal_cabinet():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*Locators.main_login_button).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_email))
    driver.find_element(*Locators.login_email).send_keys(MY_ACCOUNT["email"])
    driver.find_element(*Locators.login_password).send_keys(MY_ACCOUNT["password"])
    driver.find_element(*Locators.login_button).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
    driver.find_element(*Locators.personal_account_button).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.logout_button))
    driver.find_element(*Locators.logout_button).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.login_button))
    assert driver.find_element(*Locators.login_button).text == 'Войти'
    driver.quit()