from playwright.sync_api import expect
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

class TestOrder:
    def test_successful_order(self, page):
        page.goto(BASE_URL)
        page.get_by_role("button", name="Заказать").first.click()
        page.get_by_placeholder("Имя").fill("Иван")
        page.get_by_placeholder("Фамилия").fill("Иванов")
        page.get_by_placeholder("Адрес").fill("Разина 66")
        page.get_by_placeholder("Станция метро").click()
        page.get_by_text("Чистые пруды").click()
        page.get_by_placeholder("Телефон").fill("89508776655")
        page.get_by_role("button", name="Далее").click()
        page.get_by_placeholder("Когда привезти самокат").fill("21.12.2026")
        page.get_by_placeholder("Когда привезти самокат").press("Enter")
        page.locator(".Dropdown-placeholder").click()
        page.get_by_text("сутки", exact = True).click()
        page.get_by_text("чёрный жемчуг").click()
        page.get_by_role("button", name="Заказать").nth(1).click()
        page.get_by_role("button", name="Да",exact = True).click()

        expect(page.get_by_text("Заказ оформлен")).to_be_visible()



    def test_empty_required_field(self, page):

        page.goto(BASE_URL)
        page.get_by_role("button", name="Заказать").first.click()
        page.get_by_placeholder("Имя").fill("Иван")
        page.get_by_placeholder("Адрес").fill("Разина 66")
        page.get_by_placeholder("Станция метро").click()
        page.get_by_text("Чистые пруды").click()
        page.get_by_placeholder("Телефон").fill("89508776655")
        page.get_by_role("button", name="Далее").click()

        expect(page.get_by_text("Введите корректную фамилию")).to_be_visible()
        

    def test_invalid_phone_format(self, page):
        
        page.goto(BASE_URL)
        page.get_by_role("button", name="Заказать").first.click()
        page.get_by_placeholder("Имя").fill("Иван")
        page.get_by_placeholder("Фамилия").fill("Иванов")
        page.get_by_placeholder("Адрес").fill("Разина 66")
        page.get_by_placeholder("Станция метро").click()
        page.get_by_text("Чистые пруды").click()
        page.get_by_placeholder("Телефон").fill("89508")
        page.get_by_role("button", name="Далее").click()

        expect(page.get_by_text("Введите корректный номер")).to_be_visible()


