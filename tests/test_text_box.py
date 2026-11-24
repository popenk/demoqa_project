import time

import data
from pages.text_box_page import TextBoxPage


class TestTextBoxPage:

    def test_text_box_page_has_expected_url(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)
        time.sleep(2)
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
        """Ход работы
        1. Открыть страницу по адресу https://demoqa.com/text_box
        2. Заполнить поле full name
        3. Заполнить email
        4. Заполнить поле current address
        5. Заполнить поле permanent address
        6. Нажать кнопку submit
        7. Проверить поле full name
        8. Проверить email
        9. Проверить поле current address
        10. Проверить поле permanent address
        """
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)
        text_box_page.fill_up_full_name("Федор Иванов")
        text_box_page.fill_up_email("fedor@gmail.com")
        text_box_page.fill_up_current_address("Советская")
        text_box_page.fill_up_permanent_address("Советская 258")
        text_box_page.scroll_to_button()
        text_box_page.submit()

        assert "Федор Иванов" in text_box_page.get_full_name()
        assert "fedor@gmail.com" in text_box_page.get_email()
        assert "Советская" in text_box_page.get_current_address()
        assert "Советская 258" in text_box_page.get_permanent_address()
    
    def test_text_page_email_error(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)
        text_box_page.fill_up_full_name("fedor")
        text_box_page.fill_up_email("vasya")
        text_box_page.fill_up_current_address("123")
        text_box_page.fill_up_permanent_address("321")
        text_box_page.scroll_to_button()
        text_box_page.submit()

        assert text_box_page.is_border_email_red()

    def test_text_page_email_not_fill(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX_URL)
        text_box_page.fill_up_full_name("fedor")
        text_box_page.fill_up_email("")
        text_box_page.fill_up_current_address("123")
        text_box_page.fill_up_permanent_address("321")
        text_box_page.scroll_to_button()
        text_box_page.submit()
        
        assert text_box_page.is_border_email_red
                                   