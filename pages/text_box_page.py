import allure

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class TextBoxPage(BasePage):
    TITLE_H1 = (By.XPATH, ".//h1")
    FULL_NAME_FORM = (By.XPATH, ".//input[@id='userName']")
    EMAIL_FORM = (By.XPATH, ".//input[@id='userEmail']")
    CURRENT_ADDRESS_FORM = (By.XPATH, ".//textarea[@id='currentAddress']")
    PERMANENT_ADDRESS_FORM = (By.XPATH, ".//textarea[@id='permanentAddress']")
    BTN_SUBMIT = (By.XPATH, ".//button[@id='submit']")
    FULL_NAME_TEXT = (By.XPATH, ".//p[@id='name']")
    EMAIL_TEXT = (By.XPATH, ".//p[@id='email']")
    CURRENT_ADDRESS_TEXT = (By.XPATH, ".//p[@id='currentAddress']")
    PERMANENT_ADDRESS_TEXT = (By.XPATH, ".//p[@id='permanentAddress']")
    DATA = (By.XPATH, ".//div[@id='output']")
    
    @allure.step('fill up full name text area')
    def fill_up_full_name(self, full_name):
        self.input(TextBoxPage.FULL_NAME_FORM, full_name)
    
    @allure.step('fill up email text area')
    def fill_up_email(self, email):
        self.input(TextBoxPage.EMAIL_FORM, email)

    @allure.step('fill up currentaddress text area')
    def fill_up_current_address(self, current_address):
        self.input(TextBoxPage.CURRENT_ADDRESS_FORM, current_address)
    
    @allure.step('fill up permanentaddress text area')
    def fill_up_permanent_address(self, permanent_address):
        self.input(TextBoxPage.PERMANENT_ADDRESS_FORM, permanent_address)
    
    @allure.step('scroll to submit button')
    def scroll_to_submit_button(self):
        self.scroll_to(TextBoxPage.BTN_SUBMIT)

    @allure.step('click on submit button')
    def click_submit(self):
        self.click(TextBoxPage.BTN_SUBMIT)

    @allure.step('get full name information')
    def get_full_name(self):
        return self.get_text(TextBoxPage.FULL_NAME_TEXT)
    
    @allure.step('get email information')
    def get_email(self):
        return self.get_text(TextBoxPage.EMAIL_TEXT)
    
    @allure.step('get currentaddress information')
    def get_current_address(self):
        return self.get_text(TextBoxPage.CURRENT_ADDRESS_TEXT)
    
    @allure.step('get pernamentaddress information')
    def get_permanent_address(self):
        return self.get_text(TextBoxPage.PERMANENT_ADDRESS_TEXT)
    
    @allure.step('get data information')
    def get_full_data(self):
        return self.get_text(TextBoxPage.DATA)

    @allure.step('get addribute from email')
    def get_attribute_from_email(self):
        return self.get_attribute_by_class(TextBoxPage.EMAIL_FORM)
    
    @allure.step('check border email field red')
    def is_border_email_red(self):
        return 'field-error' in self.get_attribute(TextBoxPage.EMAIL_FORM, 'class')
    