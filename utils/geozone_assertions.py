import json
from pathlib import Path

from jsonschema import FormatChecker, validate
from playwright.sync_api import Response

from pages.geozones_page import GeozonesPage


def get_created_geozone(
    geozones_page: GeozonesPage, response: Response, name: str
) -> dict:
    assert response.status == 200, f"Expected status code 200, got {response.status}"

    geozone_id = response.json()
    assert isinstance(
        geozone_id, int
    ), f"Expected geozone ID to be an integer, got {type(geozone_id).__name__}"

    geozones_data = geozones_page.get_geozone_by_name(name)

    created_geozone = next(
        (item for item in geozones_data["items"] if item["id"] == geozone_id),
        None,
    )

    assert (
        created_geozone is not None
    ), f"Created geozone with ID {geozone_id} was not found in geozones list"

    return created_geozone


def validate_geozone_schema(
    geozone: dict,
    schema_name: str,
) -> None:
    schema_path = (
        Path(__file__).resolve().parents[1] / "tests" / "schemas" / schema_name
    )

    with schema_path.open(encoding="utf-8") as schema_file:
        schema = json.load(schema_file)

    validate(
        instance=geozone,
        schema=schema,
        format_checker=FormatChecker(),
    )


def assert_geozone_is_inactive(
    geozones_page: GeozonesPage,
    name: str,
) -> None:
    geozones_data = geozones_page.get_geozone_by_name(name, active_only=False)

    deactivated_geozone = next(
        (item for item in geozones_data["items"] if item["name"] == name),
        None,
    )

    assert (
        deactivated_geozone is not None
    ), f"Deactivated geozone {name!r} was not found in API response"

    assert deactivated_geozone["is_active"] is False, (
        f"Expected geozone {name!r} to be inactive, "
        f"but is_active is {deactivated_geozone['is_active']}"
    )


def assert_circle_geozone_data(
    geozone: dict,
    name: str,
    description: str,
) -> None:
    assert geozone["name"] == name
    assert geozone["description"] == description
    assert geozone["type"] == "circle"
    assert geozone["settings"]["radius"] > 0
    assert geozone["is_active"] is True


def assert_polygon_geozone_data(
    geozone: dict,
    name: str,
    description: str,
) -> None:
    assert geozone["name"] == name
    assert geozone["description"] == description
    assert geozone["type"] == "polygon"
    assert geozone["area_m2"] > 0
    assert geozone["is_active"] is True
