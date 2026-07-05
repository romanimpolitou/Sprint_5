from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators

class BlocksInConstructor:

    def test_constructor_navigates_to_buns_section():
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.sauces).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.selected_block))
        assert driver.find_element(*Locators.selected_block).is_displayed()
        driver.quit()

    def test_constructor_navigates_to_sauces_section():
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.fillings).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.selected_block))
        assert driver.find_element(*Locators.selected_block).text == 'Начинки'
        driver.quit()

    def test_constructor_navigates_to_fillings_section():
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        driver.find_element(*Locators.sauces).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.selected_block))
        driver.find_element(*Locators.buns).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.selected_block))
        assert driver.find_element(*Locators.selected_block).text == 'Булки'
        driver.quit()