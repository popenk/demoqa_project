import time

import tests.data as data
from pages.text_box_page import TextBoxPage


class TestTextBoxPage:

    def test_text_box_page_has_expected_url(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)

        assert text_box_page.current_url == data.TEXT_BOX_URL

    def test_text_box_page_expected_title_h1(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)

        time.sleep(2)
        assert (
        text_box_page.get_text(TextBoxPage.TITLE_H1)
       == data.TITLE_H1_TEXT_BOX
        )
        
    def test_text_box_with_expected_data(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)
        
        time.sleep(2)
        
    def test_text_box_form_with_oll_expected_data(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)
        text_box_page.fill_up_full_name("Иван Иванов")
        text_box_page.fill_up_email("ab@example.com")
        text_box_page.fill_up_permanent_address("1245")
        
        text_box_page.scroll_to_submit_button()
        text_box_page.submit()
        
        assert "Иван Иванов" in text_box_page.get_full_name()
        assert "ab@example.com" in text_box_page.get_email()
        assert "1234" in text_box_page.get_current_address()
        assert "1245" in text_box_page.get_permanent_address()
        
    def test_text_box_form_without_email(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)
        text_box_page.fill_up_full_name("Иван Иванов")
        text_box_page.fill_up_current_address("1234")
        text_box_page.fill_up_permanent_address("1245")
            
        text_box_page.scroll_to_submit_button()
        text_box_page.submit()
         
        assert "Иван Иванов" in text_box_page.get_full_name()
        assert "Email: " not in text_box_page.get_full_data()
        assert "1234" in text_box_page.get_current_address()
        assert "1245" in text_box_page.get_permanent_address()
         
    def test_text_box_email_error(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)
        text_box_page.fill_up_full_name("Иван Иванов")
        text_box_page.fill_up_email("email-error")
        text_box_page.fill_up_current_address("1234")
        text_box_page.fill_up_permanent_address("1245")
           
        text_box_page.scroll_to_submit_button()
        text_box_page.submit()
             
        assert "Иван Иванов" in text_box_page.get_full_name()
        assert text_box_page.is_border_email_red()
        assert "1234" in text_box_page.get_current_address()
        assert "1245" in text_box_page.get_permanent_address()
                          