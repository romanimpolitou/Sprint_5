from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from data import MY_ACCOUNT

class TestLogin:

    def test_login_via_main_page_button(self, driver):
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.main_login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_email))
        driver.find_element(*Locators.login_email).send_keys(MY_ACCOUNT["email"])
        driver.find_element(*Locators.login_password).send_keys(MY_ACCOUNT["password"])
        driver.find_element(*Locators.login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        assert driver.find_element(*Locators.make_order_button).text == 'Оформить заказ'


    def test_login_via_registration_form_link(self, driver):
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.main_login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_email))
        driver.find_element(*Locators.register_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.button_login_in_registration_form))
        driver.find_element(*Locators.button_login_in_registration_form).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_button))
        driver.find_element(*Locators.login_email).send_keys(MY_ACCOUNT["email"])
        driver.find_element(*Locators.login_password).send_keys(MY_ACCOUNT["password"])
        driver.find_element(*Locators.login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        assert driver.find_element(*Locators.make_order_button).text == 'Оформить заказ'


    def test_login_via_personal_account_button(self, driver):
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.account_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_button))
        driver.find_element(*Locators.login_email).send_keys(MY_ACCOUNT["email"])
        driver.find_element(*Locators.login_password).send_keys(MY_ACCOUNT["password"])
        driver.find_element(*Locators.login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        assert driver.find_element(*Locators.make_order_button).text == 'Оформить заказ'


    def test_login_via_password_recovery_form_button(self, driver):
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.main_login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_button))
        driver.find_element(*Locators.forgot_password_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_forgot_password_button))
        driver.find_element(*Locators.login_forgot_password_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_button))
        driver.find_element(*Locators.login_email).send_keys(MY_ACCOUNT["email"])
        driver.find_element(*Locators.login_password).send_keys(MY_ACCOUNT["password"])
        driver.find_element(*Locators.login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        assert driver.find_element(*Locators.make_order_button).text == 'Оформить заказ'

    