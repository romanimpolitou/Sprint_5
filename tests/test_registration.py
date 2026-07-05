from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators

class TestRegistration:

    def test_registration_success_creates_account(self, driver, new_user):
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

    def test_registration_fails_with_invalid_password_less_than_6_chars(self, driver, new_user):
        driver.get("https://stellarburgers.education-services.ru/")
        new_user["password"] = "qwert"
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