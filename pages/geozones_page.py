from pathlib import Path
from urllib.parse import urlencode

from playwright.sync_api import Locator, Page, Response, expect


class GeozonesPage:
    PATH = "/geozones"
    HEADING = "Geozones"

    CIRCLE_TAB = "Circle"
    POLYGON_TAB = "Polygon"

    NAME_PLACEHOLDER = "Enter name"
    DESCRIPTION_PLACEHOLDER = "Enter geozone description"

    SUCCESS_TOAST = "Geozone successfully created"
    IMPORT_SUCCESS_TOAST = "Geozone imported successfully"

    DEACTIVATE_MENU_ITEM = "Deactivate"

    def __init__(self, page: Page) -> None:
        self._page = page
        self._geozones_link = page.locator(f'a[href="{self.PATH}"]')
        self._page_heading = page.get_by_role("heading", name=self.HEADING, exact=True)
        self._create_button = page.get_by_test_id("createButton")
        self._circle_tab = page.get_by_role("tab", name=self.CIRCLE_TAB, exact=True)
        self._polygon_tab = page.get_by_role("tab", name=self.POLYGON_TAB, exact=True)
        self._geozone_name_input = page.get_by_role(
            "textbox", name=self.NAME_PLACEHOLDER
        )
        self._geozone_description_input = page.get_by_role(
            "textbox", name=self.DESCRIPTION_PLACEHOLDER
        )
        self._geojson_file_input = page.locator('input[type="file"]')
        self._save_button = page.get_by_test_id("geozone-save")
        self._search_input = page.get_by_test_id("search")
        self._geozone_item = page.get_by_test_id("geozoneItem")
        self._map_canvas = page.locator("canvas").nth(1)
        self._success_toast = page.get_by_text(self.SUCCESS_TOAST, exact=True)
        self._import_success_toast = page.get_by_text(
            self.IMPORT_SUCCESS_TOAST, exact=True
        )
        self._deactivate_menu_item = page.get_by_role(
            "menuitem",
            name=self.DEACTIVATE_MENU_ITEM,
            exact=True,
        )
        self._confirmation_dialog = page.get_by_role("dialog")
        self._deactivate_button = self._confirmation_dialog.get_by_role(
            "button",
            name=self.DEACTIVATE_MENU_ITEM,
            exact=True,
        )

    def open(self) -> None:
        self._geozones_link.click()
        expect(self._page_heading).to_be_visible()
        expect(self._create_button).to_be_visible()

    def create_circle_form_geozone(self, name: str, description: str) -> None:
        self._open_create_form()
        self._circle_tab.click()
        self._geozone_name_input.fill(name)
        self._geozone_description_input.fill(description)

        expect(self._map_canvas).to_be_visible()

        center_point, radius_point = self._get_circle_points()
        self._map_canvas.click(position=center_point)

        # The map processes drawing points internally without exposing a reliable DOM state to wait for.
        # A short delay allows the first point to be processed before placing the second one.
        self._page.wait_for_timeout(600)

        self._map_canvas.click(position=radius_point)

        expect(self._save_button).to_be_enabled()
        self._save_button.click()

        expect(self._success_toast).to_be_visible()

    def create_circle_and_get_response(self, name: str, description: str) -> Response:
        with self._page.expect_response(
            lambda response: (
                response.url.endswith("/api/geozones")
                and response.request.method == "POST"
            )
        ) as response_info:
            self.create_circle_form_geozone(name, description)

        return response_info.value

    def get_geozone_by_name(self, name: str, active_only: bool = True) -> dict:
        params = {
            "limit": 500,
            "offset": 0,
            "name__ilike": name,
        }

        if active_only:
            params["is_active__is"] = "true"

        query_params = urlencode(params)

        response = self._page.context.request.post(
            f"{self._page.url.split('/geozones')[0]}/api/geozones/list?{query_params}",
            data={"name": "asc"},
        )

        assert response.status == 200, (
            f"Failed to get geozones by name. Status: {response.status}, "
            f"Response: {response.text()}"
        )

        return response.json()

    def _get_circle_points(self) -> tuple[dict[str, float], dict[str, float]]:
        bounds = self._map_canvas.bounding_box()
        if bounds is None:
            raise RuntimeError("The Geozones map canvas is not visible.")

        center_x = bounds["width"] * 0.3
        center_y = bounds["height"] / 2

        radius_offset = min(bounds["width"], bounds["height"]) * 0.1

        center_point = {
            "x": center_x,
            "y": center_y,
        }

        radius_point = {
            "x": center_x + radius_offset,
            "y": center_y + radius_offset,
        }

        return center_point, radius_point

    def import_polygon(
        self,
        polygon_path: Path,
        name: str,
        description: str,
    ) -> Response:
        self._open_create_form()
        self._polygon_tab.click()
        self._upload_geojson_file(polygon_path)
        self._geozone_name_input.fill(name)
        self._geozone_description_input.fill(description)

        expect(self._save_button).to_be_enabled()

        with self._page.expect_response(
            lambda response: (
                response.url.endswith("/api/geozones")
                and response.request.method == "POST"
            )
        ) as response_info:
            self._save_button.click()

        response = response_info.value

        expect(self._import_success_toast).to_be_visible()

        return response

    def _upload_geojson_file(self, file_path: Path) -> None:
        self._geojson_file_input.set_input_files(file_path)

    def search(self, name: str) -> None:
        self._search_input.fill(name)

    def geozone_card(self, name: str) -> Locator:
        return self._geozone_item.filter(has=self._page.get_by_text(name, exact=True))

    def geozone_visibility_button(self, card: Locator) -> Locator:
        return card.get_by_test_id("rd-geozone-card-visibility")

    def geozone_actions_button(self, card: Locator) -> Locator:
        return card.get_by_test_id("rd-geozone-card-actions")

    def verify_geozone_card_visible(self, name: str) -> None:
        geozone_card = self.geozone_card(name)

        expect(geozone_card).to_be_visible()
        expect(self.geozone_visibility_button(geozone_card)).to_be_visible()
        expect(self.geozone_actions_button(geozone_card)).to_be_visible()

    def verify_geozone_card_not_visible(self, name: str) -> None:
        expect(self.geozone_card(name)).to_have_count(0)

    def verify_geozone_card_found(self, name: str) -> Locator:
        card = self.geozone_card(name)
        expect(card).to_have_count(1)
        return card

    def deactivate_geozone(self, name: str) -> None:
        self.search(name)
        card = self.verify_geozone_card_found(name)
        self._deactivate_geozone_card(card, name)

    def _deactivate_geozone_card(self, card: Locator, name: str) -> None:
        self.geozone_actions_button(card).click()
        self._deactivate_menu_item.click()

        expect(self._confirmation_dialog).to_be_visible()
        self._deactivate_button.click()
        self.verify_geozone_card_not_visible(name)

    def deactivate_geozone_if_present(self, name: str) -> None:
        self.search(name)
        card = self.geozone_card(name)

        try:
            expect(card).to_have_count(1)
        except AssertionError:
            count = card.count()

            if count == 0:
                return

            raise RuntimeError(
                f"Expected one geozone named {name!r}, found {count}; "
                "refusing to deactivate an ambiguous match."
            ) from None

        self._deactivate_geozone_card(card, name)

    def _open_create_form(self) -> None:
        self._create_button.click()
        expect(self._geozone_name_input).to_be_visible()
