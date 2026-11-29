from collections.abc import Callable

import pytest

from pages.geozones_page import GeozonesPage
from utils.geozone_assertions import (
    assert_circle_geozone_data,
    assert_geozone_is_inactive,
    assert_polygon_geozone_data,
    get_created_geozone,
    validate_geozone_schema,
)
from utils.geozone_helpers import create_geozone, prepare_geozone


def test_user_can_create_circle_geozone(
    geozone_cleanup: tuple[GeozonesPage, Callable[[str], None]],
) -> None:
    geozones_page, geozone_name, geozone_description = prepare_geozone(
        geozone_cleanup, "circle"
    )

    response = geozones_page.create_circle_and_get_response(
        geozone_name, geozone_description
    )

    created_geozone = get_created_geozone(geozones_page, response, geozone_name)

    validate_geozone_schema(
        created_geozone,
        "circle_geozone.schema.json",
    )

    assert_circle_geozone_data(
        created_geozone,
        geozone_name,
        geozone_description,
    )

    geozones_page.search(geozone_name)
    geozones_page.verify_geozone_card_visible(geozone_name)


def test_user_can_import_polygon_geozone(
    geozone_cleanup: tuple[GeozonesPage, Callable[[str], None]],
) -> None:
    geozones_page, geozone_name, geozone_description = prepare_geozone(
        geozone_cleanup, "polygon"
    )

    response = create_geozone(
        geozones_page,
        "polygon",
        geozone_name,
        geozone_description,
    )

    assert response is not None

    created_geozone = get_created_geozone(geozones_page, response, geozone_name)

    validate_geozone_schema(
        created_geozone,
        "polygon_geozone.schema.json",
    )

    assert_polygon_geozone_data(
        created_geozone,
        geozone_name,
        geozone_description,
    )

    geozones_page.search(geozone_name)
    geozones_page.verify_geozone_card_visible(geozone_name)


@pytest.mark.parametrize(
    "geozone_type",
    ["circle", "polygon"],
    ids=["circle", "polygon"],
)
def test_user_can_deactivate_geozone(
    geozone_cleanup: tuple[GeozonesPage, Callable[[str], None]],
    geozone_type: str,
) -> None:
    geozones_page, geozone_name, geozone_description = prepare_geozone(
        geozone_cleanup, geozone_type
    )

    create_geozone(
        geozones_page,
        geozone_type,
        geozone_name,
        geozone_description,
    )

    geozones_page.search(geozone_name)
    geozones_page.verify_geozone_card_visible(geozone_name)

    geozones_page.deactivate_geozone(geozone_name)
    geozones_page.verify_geozone_card_not_visible(geozone_name)

    assert_geozone_is_inactive(geozones_page, geozone_name)
