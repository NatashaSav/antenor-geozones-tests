from playwright.sync_api import Page, expect


class MonitoringPage:
    PATH = "/monitoring"
    HEADING = "Object monitoring"

    def __init__(self, page: Page, base_url: str) -> None:
        self._page = page
        self._url = f"{base_url}{self.PATH}"
        self._heading = page.get_by_role(
            "heading",
            name=self.HEADING,
            exact=True,
        )

    def verify_page_loaded(self) -> None:
        expect(self._page).to_have_url(self._url)
        expect(self._heading).to_be_visible()
