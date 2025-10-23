from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data.locators import StartPageLocators as locator
from data.data import TestDataStatic as td
from data.helpers import TestDataCreation as new

class TestUserRegistrtation:
    
    def test_user_registration_valid_email_sucess(self, browser):
        wait = WebDriverWait(browser, 10)

        # Нажать кнопку «Вход и регистрация».
        browser.find_element(*locator.enter_and_register_button).click()
        
        # Нажать кнопку «Нет аккаунта».
        wait.until(EC.element_to_be_clickable(locator.ent_no_account_button)).click()
        
        # Заполнить все поля формы регистрации и нажать кнопку «Создать аккаунт».
        new_user = new.new_user()
        wait.until(EC.presence_of_element_located(locator.reg_email_input)).send_keys(new_user['login'])
        browser.find_element(*locator.reg_password_input).send_keys(new_user['password'])
        browser.find_element(*locator.reg_confirm_password_input).send_keys(new_user['password'])
        browser.find_element(*locator.reg_create_button).click()
        
        # Проверить: произошёл переход на главную страницу, отображается аватар и имя пользователя.
        wait.until(EC.visibility_of_element_located(locator.avatar))
        avatar_is_displayed = browser.find_element(*locator.avatar).is_displayed()
        user_name_is_displayed = browser.find_element(*locator.user_name).is_displayed()
        assert avatar_is_displayed and user_name_is_displayed

    def test_user_registration_invalid_email_error(self, browser):
        wait = WebDriverWait(browser, 10)

        browser.find_element(*locator.enter_and_register_button).click()
        wait.until(EC.element_to_be_clickable(locator.ent_no_account_button)).click()

        wait.until(EC.presence_of_element_located(locator.reg_email_input)).send_keys(td.invalid_email_user['login'])
        browser.find_element(*locator.reg_password_input).send_keys(td.invalid_email_user['password'])
        browser.find_element(*locator.reg_confirm_password_input).send_keys(td.invalid_email_user['password'])
        browser.find_element(*locator.reg_create_button).click()

        wait.until(EC.visibility_of_element_located(locator.reg_error_message))

        # Повторно ищем элементы после возможного обновления страницы
        email_input_border = wait.until(EC.presence_of_element_located(locator.reg_email_input_border))
        password_input_border = browser.find_element(*locator.reg_password_input_border)
        confirm_password_border = browser.find_element(*locator.reg_confirm_password_border)
        error_message = browser.find_element(*locator.reg_error_message)

        expected_red = 'rgba(255, 105, 114, 1)'
        email_border_is_red = email_input_border.value_of_css_property('border-bottom-color') == expected_red
        password_border_is_red = password_input_border.value_of_css_property('border-bottom-color') == expected_red
        confirm_password_is_red = confirm_password_border.value_of_css_property('border-bottom-color') == expected_red
        error_message_is_displayed = error_message.is_displayed()

        assert email_border_is_red and password_border_is_red and confirm_password_is_red and error_message_is_displayed

    def test_user_registration_user_exist_error(self, browser):
        wait = WebDriverWait(browser, 10)

        browser.find_element(*locator.enter_and_register_button).click()
        wait.until(EC.element_to_be_clickable(locator.ent_no_account_button)).click()

        wait.until(EC.presence_of_element_located(locator.reg_email_input)).send_keys(td.user_exist['login'])
        browser.find_element(*locator.reg_password_input).send_keys(td.user_exist['password'])
        browser.find_element(*locator.reg_confirm_password_input).send_keys(td.user_exist['password'])
        browser.find_element(*locator.reg_create_button).click()

        wait.until(EC.visibility_of_element_located(locator.reg_error_message))
        # Повторно ищем элементы после обновления DOM
        email_input_border = wait.until(EC.presence_of_element_located(locator.reg_email_input_border))
        password_input_border = browser.find_element(*locator.reg_password_input_border)
        confirm_password_border = browser.find_element(*locator.reg_confirm_password_border)
        error_message = browser.find_element(*locator.reg_error_message)

        expected_red = 'rgba(255, 105, 114, 1)'
        email_border_is_red = email_input_border.value_of_css_property('border-bottom-color') == expected_red
        password_border_is_red = password_input_border.value_of_css_property('border-bottom-color') == expected_red
        confirm_password_is_red = confirm_password_border.value_of_css_property('border-bottom-color') == expected_red
        error_message_is_displayed = error_message.is_displayed()

        assert email_border_is_red and password_border_is_red and confirm_password_is_red and error_message_is_displayed
