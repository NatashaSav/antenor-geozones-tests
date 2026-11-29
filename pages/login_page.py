from playwright.sync_api import Page


class LoginPage:
    PATH = "/login"
    EMAIL_PLACEHOLDER = "Enter your email"
    PASSWORD_PLACEHOLDER = "Enter your password"
    SIGN_IN_BUTTON = "Sign In"

    def __init__(self, page: Page, base_url: str) -> None:
        self._page = page
        self._url = f"{base_url}{self.PATH}"
        self._email_input = page.get_by_placeholder(self.EMAIL_PLACEHOLDER, exact=True)
        self._password_input = page.get_by_placeholder(
            self.PASSWORD_PLACEHOLDER, exact=True
        )
        self._sign_in_button = page.get_by_role(
            "button", name=self.SIGN_IN_BUTTON, exact=True
        )

    def open(self) -> None:
        self._page.goto(self._url)

    def sign_in(self, email: str, password: str) -> None:
        self._email_input.fill(email)
        self._password_input.fill(password)
        self._sign_in_button.click()
