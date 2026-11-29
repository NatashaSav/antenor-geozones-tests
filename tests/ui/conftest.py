import os

from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect
from dotenv import load_dotenv

from pages.geozones_page import GeozonesPage
from pages.login_page import LoginPage

load_dotenv(Path(__file__).resolve().parents[2] / ".env")


@dataclass(frozen=True)
class Credentials:
    username: str = field(repr=False)
    password: str = field(repr=False)


@pytest.fixture(scope="session")
def ui_base_url() -> str:
    base_url = os.getenv("UI_BASE_URL")
    if not base_url:
        pytest.fail("UI_BASE_URL is not configured in the .env file.")

    return base_url


@pytest.fixture(scope="session")
def credentials() -> Credentials:
    username = os.getenv("ANTENOR_USERNAME")
    password = os.getenv("ANTENOR_PASSWORD")
    if not username or not password:
        pytest.fail(
            "Set ANTENOR_USERNAME and ANTENOR_PASSWORD in the target project's "
            ".env file or process environment."
        )

    return Credentials(username=username, password=password)


@pytest.fixture
def geozone_cleanup(
    page: Page,
    ui_base_url: str,
    credentials: Credentials,
) -> Iterator[tuple[GeozonesPage, Callable[[str], None]]]:
    login_page = LoginPage(page, ui_base_url)
    login_page.open()
    login_page.sign_in(credentials.username, credentials.password)

    expect(page).to_have_url(f"{ui_base_url}/monitoring")

    geozones_page = GeozonesPage(page)
    geozones_page.open()
    created_geozones: list[str] = []

    def register_geozone(name: str) -> None:
        created_geozones.append(name)

    yield geozones_page, register_geozone

    cleanup_failures: list[str] = []

    for geozone_name in reversed(created_geozones):
        try:
            geozones_page.deactivate_geozone_if_present(geozone_name)
        except Exception as error:
            cleanup_failures.append(
                f"{geozone_name!r}: {type(error).__name__}: {error}"
            )

    if cleanup_failures:
        pytest.fail(
            "Failed to clean up these test geozones:\n- "
            + "\n- ".join(cleanup_failures),
            pytrace=False,
        )
