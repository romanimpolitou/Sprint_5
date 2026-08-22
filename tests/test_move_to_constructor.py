from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from data import MY_ACCOUNT

class MoveToConstructor:

    def test_navigation_from_personal_account_to_constructor(self, driver):
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.main_login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_email))
        driver.find_element(*Locators.login_email).send_keys(MY_ACCOUNT["email"])
        driver.find_element(*Locators.login_password).send_keys(MY_ACCOUNT["password"])
        driver.find_element(*Locators.login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        driver.find_element(*Locators.personal_account_button).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.profile))
        driver.find_element(*Locators.constructor_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        assert driver.find_element(*Locators.make_order_button).text == 'Оформить заказ'

    def test_navigation_from_personal_cabinet_to_main_via_logo(self, driver):
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.main_login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_email))
        driver.find_element(*Locators.login_email).send_keys(MY_ACCOUNT["email"])
        driver.find_element(*Locators.login_password).send_keys(MY_ACCOUNT["password"])
        driver.find_element(*Locators.login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        driver.find_element(*Locators.personal_account_button).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.profile))
        driver.find_element(*Locators.logo).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        assert driver.find_element(*Locators.make_order_button).text == 'Оформить заказ'