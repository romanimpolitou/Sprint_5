from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from data import MY_ACCOUNT

class TestMoveToAccount:

    def test_navigation_to_personal_account_via_click(self, driver):
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.main_login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.login_email))
        driver.find_element(*Locators.login_email).send_keys(MY_ACCOUNT["email"])
        driver.find_element(*Locators.login_password).send_keys(MY_ACCOUNT["password"])
        driver.find_element(*Locators.login_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.make_order_button))
        driver.find_element(*Locators.personal_account_button).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.profile))
        assert driver.find_element(*Locators.profile).text == 'Профиль'