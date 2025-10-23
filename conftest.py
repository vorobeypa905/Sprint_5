import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from data.helpers import TestDataCreation as new
from data.data import TestDataStatic as td
from data.locators import StartPageLocators as locator


@pytest.fixture(scope="function")
def browser():
    driver = webdriver.Chrome()
    driver.get(td.start_page)
    yield driver
    driver.quit()   

@pytest.fixture(scope="function")
def new_user(browser):
    wait = WebDriverWait(browser, 5)

    # Нажать кнопку «Вход и регистрация».
    wait.until(EC.element_to_be_clickable(locator.enter_and_register_button)).click()

    # Нажать кнопку «Нет аккаунта».
    wait.until(EC.element_to_be_clickable(locator.ent_no_account_button)).click()


    new_user = new.new_user()
    # Заполнить поле Email формы регистрации и нажать кнопку «Создать аккаунт».
    browser.find_element(*locator.reg_email_input).send_keys(new_user['login'])
    browser.find_element(*locator.reg_password_input).send_keys(new_user['password'])
    browser.find_element(*locator.reg_confirm_password_input).send_keys(new_user['password'])
    browser.find_element(*locator.reg_create_button).click()