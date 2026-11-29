from collections.abc import Callable

from playwright.sync_api import Response


from pages.geozones_page import GeozonesPage
from utils.geozone_data import get_test_data_path, prepare_geozone_data


def prepare_geozone(
    geozone_cleanup: tuple[GeozonesPage, Callable[[str], None]],
    geozone_type: str,
) -> tuple[GeozonesPage, str, str]:
    geozones_page, register_geozone = geozone_cleanup
    geozone_name, geozone_description = prepare_geozone_data(geozone_type)
    register_geozone(geozone_name)

    return geozones_page, geozone_name, geozone_description


def create_geozone(
    geozones_page: GeozonesPage,
    geozone_type: str,
    name: str,
    description: str,
) -> Response | None:
    if geozone_type == "circle":
        geozones_page.create_circle_form_geozone(name, description)
    elif geozone_type == "polygon":
        polygon_path = get_test_data_path("polygon.geojson")
        return geozones_page.import_polygon(polygon_path, name, description)
    else:
        raise ValueError(f"Unsupported geozone type: {geozone_type}")

    return None
