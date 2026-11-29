from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.monitoring_page import MonitoringPage


def test_user_can_sign_in(
    page: Page,
    ui_base_url: str,
    credentials,
) -> None:

    login_page = LoginPage(page, ui_base_url)
    login_page.open()
    login_page.sign_in(credentials.username, credentials.password)

    monitoring_page = MonitoringPage(page, ui_base_url)
    monitoring_page.verify_page_loaded()
